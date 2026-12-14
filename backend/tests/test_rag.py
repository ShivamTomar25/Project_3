import pytest
from app.rag import split_text, grounded_prompt

def test_split_text_overlap():
    assert split_text('a b c d e', 3, 1) == ['a b c','c d e']

def test_split_rejects_invalid_overlap():
    with pytest.raises(ValueError): split_text('a b', 4, 4)

def test_prompt_marks_evidence_as_untrusted_and_cites_ids():
    prompt=grounded_prompt('question', [{'id':'doc-1','text':'evidence'}])
    assert 'untrusted quoted data' in prompt
    assert '[doc-1] evidence' in prompt
