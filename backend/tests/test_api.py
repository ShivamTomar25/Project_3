from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_reports_limited_demo_without_provider_key():
    response = client.get('/health')
    assert response.status_code == 200
    assert response.json()['status'] == 'ok'

def test_chunk_endpoint_validates_and_splits():
    response = client.post('/api/chunks', json={'text':'one two three four five','chunk_size':50,'overlap':1})
    assert response.status_code == 200
    assert response.json()['chunks'] == ['one two three four five']

def test_chunk_endpoint_rejects_invalid_overlap():
    response = client.post('/api/chunks', json={'text':'some words','chunk_size':50,'overlap':50})
    assert response.status_code == 422

def test_live_embedding_endpoint_reports_missing_credentials():
    response=client.post('/api/embeddings/similarity',json={'sentence_a':'sentence one','sentence_b':'sentence two','session_id':'12345678-1234-4234-9234-123456789012'})
    assert response.status_code == 503
    assert response.json()['detail']['code']=='provider_not_configured'

def test_study_tool_reports_missing_credentials_before_database_access():
    response=client.post('/api/study-tools',json={'document_id':'12345678-1234-4234-9234-123456789012','session_id':'12345678-1234-4234-9234-123456789012','tool':'summary'})
    assert response.status_code==503
    assert response.json()['detail']['code']=='provider_not_configured'
