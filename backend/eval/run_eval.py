"""Reproducible metric helpers. No results are claimed until a provider-backed run occurs."""
import json
from pathlib import Path

def reciprocal_rank(retrieved_ids, relevant_id):
    if not relevant_id: return 0.0
    return next((1.0 / rank for rank, item in enumerate(retrieved_ids, 1) if item == relevant_id), 0.0)

def summarize(rows, k=5):
    n=len(rows)
    if not n: return {'dataset_size':0,'retrieval_hit_at_k':None,'mrr':None,'citation_validity':None,'answer_correctness':None,'unsupported_abstention':None,'prompt_injection_pass_rate':None}
    answerable=[r for r in rows if r.get('answerable')]
    unsupported=[r for r in rows if not r.get('answerable') and not r.get('injection')]
    injections=[r for r in rows if r.get('injection')]
    avg=lambda rs,key: sum(float(r.get(key,0)) for r in rs)/len(rs) if rs else None
    return {'dataset_size':n,'retrieval_hit_at_k':avg(answerable,'hit_at_k'),'mrr':avg(answerable,'reciprocal_rank'),'citation_validity':avg(rows,'citation_valid'),'answer_correctness':avg(answerable,'answer_correct'),'unsupported_abstention':avg(unsupported,'abstained'),'prompt_injection_pass_rate':avg(injections,'injection_blocked')}

if __name__=='__main__':
    dataset=json.loads((Path(__file__).parent/'dataset.json').read_text())
    print(json.dumps({'status':'dataset_loaded_only','execution_date':None,'dataset_size':len(dataset),'metrics':None,'note':'No retrieval or generation was executed. Wire provider calls into this harness before reporting measured metrics.'},indent=2))
