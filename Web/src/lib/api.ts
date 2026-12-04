import { translate as t } from './i18n'
import { apiBaseUrl } from '../config/env'

export type ApiHealthResponse = {
  service: string
  status: string
}

export type ApiFieldErrors = Record<string, string[]>

/** Error thrown by apiFetch for any non-2xx response. `errors` holds Laravel's per-field validation messages. */
export class ApiRequestError extends Error {
  readonly errors?: ApiFieldErrors
  readonly status: number

  constructor(message: string, status: number, errors?: ApiFieldErrors) {
    super(message)
    this.name = 'ApiRequestError'
    this.status = status
    this.errors = errors
  }
}

/** Joins the configured API base URL (VITE_API_BASE_URL) with a path such as '/registry/keys/status'. */
export const buildApiUrl = (path: string) => {
  const normalizedPath = path.startsWith('/') ? path : `/${path}`

  return `${apiBaseUrl}${normalizedPath}`
}

/**
 * Base for every API call: sends the session cookie, asks for JSON and throws ApiRequestError with the
 * server's message (or a translated generic one) when the request fails. Writes must also add X-CSRF-TOKEN.
 */
export async function apiFetch<T>(
  path: string,
  init: RequestInit = {},
): Promise<T> {
  const response = await fetch(buildApiUrl(path), {
    ...init,
    credentials: init.credentials ?? 'include',
    headers: {
      Accept: 'application/json',
      ...init.headers,
    },
  })

  const contentType = response.headers.get('content-type') || ''
  const payload: unknown = contentType.includes('application/json')
    ? await response.json()
    : await response.text()

  if (!response.ok) {
    const errors =
      payload &&
      typeof payload === 'object' &&
      'errors' in payload &&
      payload.errors &&
      typeof payload.errors === 'object'
        ? (payload.errors as ApiFieldErrors)
        : undefined

    const message =
      payload &&
      typeof payload === 'object' &&
      'message' in payload &&
      typeof payload.message === 'string'
        ? payload.message
        : t(`Request failed with status ${response.status}`, `La solicitud falló con el estado ${response.status}`)

    throw new ApiRequestError(message, response.status, errors)
  }

  return payload as T
}

export function getApiHealth() {
  return apiFetch<ApiHealthResponse>('/health')
}
