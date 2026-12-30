
const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || ''

export async function analyseRequest(requestText) {
  const response = await fetch(`${API_BASE_URL}/api/analyse`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      request_text: requestText,
    }),
  })

  if (!response.ok) {
    throw new Error('Failed to analyse the client request.')
  }

  return await response.json()
}
