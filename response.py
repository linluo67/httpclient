import json


def parse_json(response):
    body = response.get('body', b'')
    if isinstance(body, bytes):
        body = body.decode('utf-8')
    return json.loads(body)


def parse_text(response, encoding='utf-8'):
    body = response.get('body', b'')
    if isinstance(body, bytes):
        return body.decode(encoding)
    return body


def parse_headers(response):
    return response.get('headers', {})


def get_status_code(response):
    return response.get('status_code', 0)


def is_success(response):
    status_code = get_status_code(response)
    return 200 <= status_code < 300


def raise_for_status(response):
    status_code = get_status_code(response)
    if status_code >= 400:
        error_msg = response.get('error', f"HTTP Error {status_code}")
        if status_code >= 500:
            raise ServerError(error_msg, status_code)
        else:
            raise ClientError(error_msg, status_code)


class HttpError(Exception):
    def __init__(self, message, status_code):
        super().__init__(message)
        self.status_code = status_code


class ClientError(HttpError):
    pass


class ServerError(HttpError):
    pass
