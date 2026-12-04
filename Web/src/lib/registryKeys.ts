/**
 * Client for the per-session registry keys (coordinators and admins).
 *
 * The personal key file is read in the browser and sent once to the API, which opens it with the passphrase
 * and keeps the unlocked domain keys ("cand", "proc") only for this session (REGISTRY_SESSION_KEY_TTL).
 * Without unlocked keys, endpoints that decrypt registry data answer 423 (registry_keys_locked).
 */
import { apiFetch } from './api'
import { getCsrfToken } from './csrf'

/** Key state of the signed-in user, as returned by GET /registry/keys/status. */
export type RegistryKeyState = {
  enrolled: boolean
  expires_in_seconds: number
  mode: string
  ttl_seconds: number
  unlocked: boolean
  unlocked_domains: string[]
  unlocked_kek_ids: string[]
}

type RegistryKeyStateResponse = { data: RegistryKeyState }

/** Reads whether the user has a key file enrolled and which domains are unlocked, and for how long. */
export async function getRegistryKeyState() {
  const response = await apiFetch<RegistryKeyStateResponse>('/registry/keys/status')
  return response.data
}

/**
 * Unlocks the user's keys for this session.
 * @param keyFile contents of the personal key file (JSON text)
 * @param passphrase passphrase of that file; a wrong one makes the API answer 422
 */
export async function unlockRegistryKeys(keyFile: string, passphrase: string) {
  const { csrfToken } = await getCsrfToken()
  const response = await apiFetch<RegistryKeyStateResponse>('/registry/keys/unlock', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', 'X-CSRF-TOKEN': csrfToken },
    body: JSON.stringify({ key_file: keyFile, passphrase }),
  })
  return response.data
}

/** Locks the keys now and forgets them on the server, before the TTL ends. */
export async function lockRegistryKeys() {
  const { csrfToken } = await getCsrfToken()
  const response = await apiFetch<RegistryKeyStateResponse>('/registry/keys/unlock', {
    method: 'DELETE',
    headers: { 'X-CSRF-TOKEN': csrfToken },
  })
  return response.data
}
