import urllib.request
import urllib.parse
import json


def get(url, headers=None, params=None, timeout=30):
    if params:
        url = f"{url}?{urllib.parse.urlencode(params)}"
    return request("GET", url, headers=headers, timeout=timeout)


def post(url, headers=None, data=None, json_data=None, timeout=30):
    return request("POST", url, headers=headers, data=data, json_data=json_data, timeout=timeout)


def put(url, headers=None, data=None, json_data=None, timeout=30):
    return request("PUT", url, headers=headers, data=data, json_data=json_data, timeout=timeout)


def delete(url, headers=None, timeout=30):
    return request("DELETE", url, headers=headers, timeout=timeout)


def patch(url, headers=None, data=None, json_data=None, timeout=30):
    return request("PATCH", url, headers=headers, data=data, json_data=json_data, timeout=timeout)


def request(method, url, headers=None, data=None, json_data=None, timeout=30):
    if headers is None:
        headers = {}
    
    body = None
    if json_data is not None:
        body = json.dumps(json_data).encode('utf-8')
        headers['Content-Type'] = 'application/json'
    elif data is not None:
        if isinstance(data, dict):
            body = urllib.parse.urlencode(data).encode('utf-8')
            headers['Content-Type'] = 'application/x-www-form-urlencoded'
        else:
            body = data.encode('utf-8') if isinstance(data, str) else data
    
    req = urllib.request.Request(url, data=body, headers=headers, method=method)
    
    try:
        response = urllib.request.urlopen(req, timeout=timeout)
        return {
            'status_code': response.getcode(),
            'headers': dict(response.headers),
            'body': response.read(),
            'url': response.geturl()
        }
    except urllib.error.HTTPError as e:
        return {
            'status_code': e.code,
            'headers': dict(e.headers),
            'body': e.read(),
            'url': url,
            'error': str(e)
        }
    except urllib.error.URLError as e:
        raise ConnectionError(f"Failed to connect: {e.reason}")
