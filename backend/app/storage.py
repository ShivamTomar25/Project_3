"""Small server-only Supabase Storage REST client for durable app assets."""
import json
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen
from typing import Optional

from .config import settings


class StorageError(RuntimeError):
    pass


class StorageNotFound(StorageError):
    pass


def configured() -> bool:
    return bool(settings.supabase_url and settings.supabase_secret_key and settings.supabase_storage_bucket)


def _base_url() -> str:
    value = settings.supabase_url.strip()
    if value.startswith('//'):
        value = 'https:' + value
    elif not value.lower().startswith(('http://', 'https://')):
        value = 'https://' + value
    return value.rstrip('/')


def _request(method: str, path: str, *, body: Optional[bytes] = None, headers: Optional[dict] = None, timeout_seconds: Optional[int] = None):
    if not configured():
        raise StorageError('Supabase Storage is not configured.')
    url = _base_url() + '/storage/v1/' + path.lstrip('/')
    request_headers = {
        'apikey': settings.supabase_secret_key,
        'Authorization': 'Bearer ' + settings.supabase_secret_key,
        **(headers or {}),
    }
    req = Request(url, data=body, headers=request_headers, method=method)
    try:
        with urlopen(req, timeout=timeout_seconds or settings.request_timeout_seconds) as response:
            return response.status, response.read(), dict(response.headers)
    except HTTPError as exc:
        if exc.code == 404:
            raise StorageNotFound('Supabase Storage object was not found.') from exc
        try: detail = exc.read().decode('utf-8',errors='replace')[:300]
        except Exception: detail = ''
        suffix = f': {detail}' if detail else ''
        raise StorageError(f'Supabase Storage request failed ({exc.code}){suffix}.') from exc
    except (URLError, TimeoutError) as exc:
        detail = getattr(exc, 'code', 'network error')
        raise StorageError(f'Supabase Storage request failed ({detail}).') from exc


def upload(path: str, data: bytes, content_type: str, *, upsert: bool = False, timeout_seconds: Optional[int] = None):
    bucket = quote(settings.supabase_storage_bucket, safe='')
    object_path = quote(path, safe='/')
    _request('POST', f'object/{bucket}/{object_path}', body=data, headers={
        'Content-Type': content_type,
        'x-upsert': 'true' if upsert else 'false',
        'cache-control': '31536000',
    }, timeout_seconds=timeout_seconds)


def download(path: str) -> bytes:
    bucket = quote(settings.supabase_storage_bucket, safe='')
    object_path = quote(path, safe='/')
    _, raw, _ = _request('GET', f'object/{bucket}/{object_path}')
    return raw


def sign_download(path: str, expires: int = 3600) -> str:
    bucket = quote(settings.supabase_storage_bucket, safe='')
    object_path = quote(path, safe='/')
    _, raw, _ = _request('POST', f'object/sign/{bucket}/{object_path}',
                          body=json.dumps({'expiresIn': expires}).encode(),
                          headers={'Content-Type': 'application/json'})
    result = json.loads(raw)
    signed = result.get('signedURL') or result.get('signedUrl')
    if not signed:
        raise StorageError('Supabase did not return a signed download URL.')
    if signed.startswith('/'):
        return _base_url() + '/storage/v1' + signed
    return signed


def list_objects(prefix: str) -> list[dict]:
    bucket = quote(settings.supabase_storage_bucket, safe='')
    _, raw, _ = _request('POST', f'object/list/{bucket}',
                         body=json.dumps({'prefix': prefix, 'limit': 100, 'offset': 0}).encode(),
                         headers={'Content-Type': 'application/json'})
    return json.loads(raw)


def delete(path: str):
    bucket = quote(settings.supabase_storage_bucket, safe='')
    _request('DELETE', f'object/{bucket}',
             body=json.dumps({'prefixes': [path]}).encode(),
             headers={'Content-Type': 'application/json'})
