/**
 * Client-side ONNX Runtime Web inference engine for Oh Hell (V2 and V3-A).
 *
 * Loads `/models/oh_hell_v2.onnx` once in the browser and evaluates any game
 * state in <1ms on CPU WASM. Translates v2 canonical card actions seamlessly
 * back to real table card IDs so the React UI stays completely suit-agnostic.
 */

import * as ort from "onnxruntime-web/wasm";
import {
  ACTION_SPACE_SIZE,
  BID_ACTION_OFFSET,
  canonToCard,
  encodeActionMask,
  encodeObservation,
  maskedSoftmax,
  NUM_CARD_ACTIONS,
  OBS_SIZE,
  VOID_OBS_SIZE,
  COUNT_OBS_SIZE,
} from "@/game/encoding";
import type { RoundState } from "@/game/engine";

export interface RankedBid {
  readonly bid: number;
  readonly prob: number;
}

export interface RankedCard {
  readonly card: number; // real table card ID (0..51)
  readonly prob: number;
}

export interface BotPrediction {
  /** Best real card ID (during playing) or null (during bidding). */
  readonly bestCard: number | null;
  /** Best bid integer 0..10 (during bidding) or null (during playing). */
  readonly bestBid: number | null;
  readonly cardProbMap: ReadonlyMap<number, number>;
  readonly bidProbMap: ReadonlyMap<number, number>;
  readonly bidProbs: readonly RankedBid[];
  readonly cardProbs: readonly RankedCard[];
  readonly latencyMs: number;
}

const DEFAULT_MODEL_URL = "/models/oh_hell_v2.onnx";

let sessionPromise: Promise<ort.InferenceSession> | null = null;
// ONNX Runtime Web WASM sessions must not execute overlapping .run() calls.
let runQueue: Promise<unknown> = Promise.resolve();

export function loadOhHellModel(modelUrl = DEFAULT_MODEL_URL): Promise<ort.InferenceSession> {
  if (!sessionPromise) {
    // Use the bundled JS glue inside onnxruntime-web/wasm and only point to
    // the static .wasm binary (avoids Vite 6 rejecting dynamic imports from /public).
    ort.env.wasm.wasmPaths = {
      wasm: "/ort/ort-wasm-simd-threaded.wasm",
    };
    ort.env.wasm.numThreads = 1;
    sessionPromise = ort.InferenceSession.create(modelUrl, {
      executionProviders: ["wasm"],
      graphOptimizationLevel: "all",
    }).catch((err) => {
      sessionPromise = null;
      throw err;
    });
  }
  return sessionPromise;
}

export async function predictForState(
  state: RoundState,
  seat?: number
): Promise<BotPrediction> {
  const session = await loadOhHellModel();
  const input = session.inputMetadata[0];
  const width = input.isTensor ? input.shape[1] : undefined;
  if (width !== OBS_SIZE && width !== VOID_OBS_SIZE && width !== COUNT_OBS_SIZE) {
    throw new Error(`Unsupported model observation width: ${width}`);
  }
  const obs = encodeObservation(state, seat, width >= VOID_OBS_SIZE, width === COUNT_OBS_SIZE);
  const mask = encodeActionMask(state, seat);
  const trumpSuit = state.trumpSuit;

  const runInference = async (): Promise<BotPrediction> => {
    const t0 = performance.now();
    const inputTensor = new ort.Tensor("float32", obs, [1, obs.length]);
    const outputs = await session.run({ obs: inputTensor });
    const logits = outputs.logits.data as Float32Array;
    const latencyMs = performance.now() - t0;

    const probs = maskedSoftmax(logits, mask);

    let bestCard: number | null = null;
    let bestBid: number | null = null;
    let bestProb = -1;
    const bidProbs: RankedBid[] = [];
    const cardProbs: RankedCard[] = [];
    const cardProbMap = new Map<number, number>();
    const bidProbMap = new Map<number, number>();

    for (let i = 0; i < ACTION_SPACE_SIZE; i++) {
      if (!mask[i]) continue;
      const p = probs[i];

      if (i < NUM_CARD_ACTIONS) {
        const realCard = canonToCard(i, trumpSuit);
        cardProbs.push({ card: realCard, prob: p });
        cardProbMap.set(realCard, p);
        if (p > bestProb) {
          bestProb = p;
          bestCard = realCard;
          bestBid = null;
        }
      } else {
        const bid = i - BID_ACTION_OFFSET;
        bidProbs.push({ bid, prob: p });
        bidProbMap.set(bid, p);
        if (p > bestProb) {
          bestProb = p;
          bestBid = bid;
          bestCard = null;
        }
      }
    }

    cardProbs.sort((a, b) => b.prob - a.prob);
    bidProbs.sort((a, b) => a.bid - b.bid);

    return {
      bestCard,
      bestBid,
      cardProbMap,
      bidProbMap,
      bidProbs,
      cardProbs,
      latencyMs,
    };
  };

  const resultPromise = runQueue.then(runInference, runInference);
  runQueue = resultPromise.catch(() => undefined);
  return resultPromise;
}
