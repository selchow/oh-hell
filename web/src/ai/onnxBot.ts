/**
 * Client-side ONNX Runtime Web inference engine for Oh Hell.
 *
 * Loads `/models/oh_hell_v1.onnx` once in the browser and evaluates any game
 * state in <2ms on CPU WASM — powering both the 3 AI opponents and Coach Mode.
 */

import * as ort from "onnxruntime-web/wasm";
import {
  ACTION_SPACE_SIZE,
  BID_ACTION_OFFSET,
  encodeActionMask,
  encodeObservation,
  maskedSoftmax,
  NUM_CARD_ACTIONS,
  OBS_SIZE,
} from "@/game/encoding";
import type { RoundState } from "@/game/engine";

export interface RankedBid {
  readonly bid: number;
  readonly prob: number;
}

export interface RankedCard {
  readonly card: number;
  readonly prob: number;
}

export interface BotPrediction {
  readonly bestAction: number;
  readonly probs: Float32Array;
  readonly bidProbs: readonly RankedBid[];
  readonly cardProbs: readonly RankedCard[];
  readonly latencyMs: number;
}

const DEFAULT_MODEL_URL = "/models/oh_hell_v1.onnx";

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
  const obs = encodeObservation(state, seat);
  const mask = encodeActionMask(state, seat);

  const runInference = async (): Promise<BotPrediction> => {
    const t0 = performance.now();
    const inputTensor = new ort.Tensor("float32", obs, [1, OBS_SIZE]);
    const outputs = await session.run({ obs: inputTensor });
    const logits = outputs.logits.data as Float32Array;
    const latencyMs = performance.now() - t0;

    const probs = maskedSoftmax(logits, mask);

    let bestAction = 0;
    let bestProb = -1;
    const bidProbs: RankedBid[] = [];
    const cardProbs: RankedCard[] = [];

    for (let i = 0; i < ACTION_SPACE_SIZE; i++) {
      if (!mask[i]) continue;
      const p = probs[i];
      if (p > bestProb) {
        bestProb = p;
        bestAction = i;
      }
      if (i < NUM_CARD_ACTIONS) {
        cardProbs.push({ card: i, prob: p });
      } else {
        bidProbs.push({ bid: i - BID_ACTION_OFFSET, prob: p });
      }
    }

    cardProbs.sort((a, b) => b.prob - a.prob);
    bidProbs.sort((a, b) => a.bid - b.bid);

    return {
      bestAction,
      probs,
      bidProbs,
      cardProbs,
      latencyMs,
    };
  };

  const resultPromise = runQueue.then(runInference, runInference);
  runQueue = resultPromise.catch(() => undefined);
  return resultPromise;
}
