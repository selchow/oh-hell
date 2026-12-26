"""Run from ml/ with PYTHONPATH=. to finish the interrupted seed 52 evaluation."""
from evaluate_long import *
from concurrent.futures import ProcessPoolExecutor
import hashlib

def paths(step):
    return {k: ROOT / f'{k}-52/model_{step*1000000}.onnx' for k in NETS}

def prepare():
    import export_onnx as ex
    import numpy as np
    ex.torch.set_num_threads(1)
    checks={}
    for step in STEPS:
        for path in paths(step).values():
            actor=ex.extract_actor_net(ex.MaskablePPO.load(str(path.with_suffix('.zip')), device='cpu'))
            if not path.exists():
                ex.export_actor_to_onnx(actor,path)
            try:
                check=dict(batch_max=ex.verify_onnx_parity(actor,path))
            except AssertionError as err:
                check=dict(batch_warning=str(err))
                print(path,err,flush=True)
                session=ex.ort.InferenceSession(str(path),providers=['CPUExecutionProvider'])
                xs=np.random.default_rng(1234).uniform(0,1,(32,475)).astype(np.float32)
                diffs=[]
                with ex.torch.inference_mode():
                    for x in xs:
                        y=actor(ex.torch.from_numpy(x[None])).numpy()
                        z=session.run(['logits'],{'obs':x[None]})[0]
                        diffs.append(float(abs(y-z).max()))
                    check['single_max']=max(diffs)
                    fixtures=ex.generate_parity_fixtures(path,2048)
                    gaps=[]
                    for f in fixtures:
                        x=np.array(f['expectedObs'],dtype=np.float32)
                        mask=np.array(f['expectedMask'])
                        a=actor(ex.torch.from_numpy(x[None])).numpy()[0]
                        b=session.run(['logits'],{'obs':x[None]})[0][0]
                        p,q=[ex.masked_softmax(v,mask) for v in (a,b)]
                        assert np.argmax(p)==np.argmax(q)
                        gaps.append(float(abs(p-q).max()))
                    check.update(legal_actions_matched=len(gaps),max_prob_gap=max(gaps))
                    print(check,flush=True)
                    assert max(gaps)<1e-4 and max(diffs)<1e-4
            checks[str(path)]=check
    (OUTPUT/'parity52.json').write_text(json.dumps(checks,indent=2))

def play_job(job):
    step,opp,final=job
    agents={k:load(str(p),{}) for k,p in paths(step).items()}
    t=tournament(agents,load(opp,{}),3000 if final else 1000,FINAL_SEED if final else CURVE_SEED)
    print(job,[v['score']['mean'] for v in t.values()],flush=True)
    return t

if __name__=='__main__':
    prepare()
    import evaluate_architecture as ea
    jobs=[(60,k,True) for k in OPPONENTS]+[(s,PRIMARY,False) for s in STEPS if s>=20]
    with ProcessPoolExecutor(max_workers=8) as pool:
        tasks={j:pool.submit(play_job,j) for j in jobs}
        cases=json.loads(Path('scenarios.json').read_text())
        hashes={}
        milestones={step:evaluate({k:load(str(p),hashes) for k,p in paths(step).items()},cases,800000) for step in STEPS}
        for k in OPPONENTS:load(k,hashes)
        ea.OPPONENTS=()
        report=study(52,paths(60),hashes,cases,3000,2000,FINAL_SEED)
        report.update(milestones=milestones,curve_seed=CURVE_SEED,curve_matches=1000,
                      curve={s:tasks[s,PRIMARY,False].result() for s in STEPS if s>=20},
                      tournaments={k:tasks[60,k,True].result() for k in OPPONENTS})
    with (OUTPUT/'52.json').open('x') as f:json.dump(report,f,ensure_ascii=False,indent=2)
    reports=[json.loads((OUTPUT/f'{s}.json').read_text()) for s in SEEDS]
    (OUTPUT/'README.md').write_text(summary(reports))
