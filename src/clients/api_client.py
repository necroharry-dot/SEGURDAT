import httpx
from flask import current_app, session


class ApiError(Exception):
    def __init__(self, message, status_code=400, errors=None):
        self.message    = message
        self.status_code = status_code
        self.errors     = errors
        super().__init__(message)


class APIClient:
    def __init__(self, token: str = None):
        self.base_url = current_app.config['API_BASE_URL']
        self.headers =  {'content-type': 'application/json'}
        token = token or session.get("token")
        if token:
            self.headers['Authorization'] = f'Bearer {token}'

    def _url(self, path: str) -> str:
        ful_url = f"{self.base_url.rstrip('/')}/{path.lstrip('/')}"
        print(f"APIClient: {ful_url}")
        return ful_url

    def _handle(self, response: httpx.Response):
        if not response.content:
            if response.status_code >= 400:
                raise ApiError(f"El servidor respondió sin contenido (status {response.status_code})", response.status_code)
            return None
    
        try:
            body = response.json()
        except Exception:
            raise ApiError(
                f'Respuesta no es JSON válido (status {response.status_code}): '
                f'{response.text[:200]}',
                response.status_code
            )

        if response.status_code >= 400:
            if isinstance(body, dict):
                message = body.get('error') or body.get('message') or 'Error del servidor'
                errors = body.get('errors')
            else:
                message = 'Error del servidor'
                errors = None
            raise ApiError(message, response.status_code, errors)

        return body

    def get(self, path: str, params=None):
        print(path)
        r = httpx.get(self._url(path), params=params, headers=self.headers, timeout=10)
        print(r.text)
        return self._handle(r)

    def post(self, path: str, data=None):
        r = httpx.post(self._url(path), json=data, headers=self.headers, timeout=10)
        print(r.text)
        return self._handle(r)

    def put(self, path: str, data=None):
        r = httpx.put(self._url(path), json=data, headers=self.headers, timeout=10)
        print(r.text)
        return self._handle(r)

    @staticmethod
    def as_list(data):
        if isinstance(data, list):
            return data
        elif isinstance(data, dict):
            return data.get('items') or data.get('data') or data.get('results') or []
        return []

    