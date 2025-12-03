import base64
import hashlib
import time


def basic_auth(username, password):
    credentials = f"{username}:{password}"
    encoded = base64.b64encode(credentials.encode('utf-8')).decode('utf-8')
    return {'Authorization': f'Basic {encoded}'}


def bearer_token(token):
    return {'Authorization': f'Bearer {token}'}


def api_key(key, header_name='X-API-Key'):
    return {header_name: key}


def oauth2(access_token, token_type='Bearer'):
    return {'Authorization': f'{token_type} {access_token}'}


def digest_auth(username, password, realm, nonce, uri, method='GET'):
    ha1 = hashlib.md5(f"{username}:{realm}:{password}".encode()).hexdigest()
    ha2 = hashlib.md5(f"{method}:{uri}".encode()).hexdigest()
    response = hashlib.md5(f"{ha1}:{nonce}:{ha2}".encode()).hexdigest()
    
    auth_header = (
        f'Digest username="{username}", '
        f'realm="{realm}", '
        f'nonce="{nonce}", '
        f'uri="{uri}", '
        f'response="{response}"'
    )
    return {'Authorization': auth_header}


def custom_auth(auth_func):
    def wrapper(*args, **kwargs):
        return auth_func(*args, **kwargs)
    return wrapper
