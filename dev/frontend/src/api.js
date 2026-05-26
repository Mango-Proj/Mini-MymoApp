const BASE_URL = 'http://localhost:8000'

async function request(method, path, body = null) {
  const opts = { method, headers: { 'Content-Type': 'application/json' }, credentials: 'include' }
  if (body) opts.body = JSON.stringify(body)
  const res  = await fetch(BASE_URL + path, opts)
  const json = await res.json().catch(() => ({}))
  if (!res.ok) throw new Error(json.detail || '요청에 실패했습니다.')
  return json
}

export const API = {
  async signup(name, email, password, phone, gender) {
    return request('POST', '/account', { name, email, password, phone, gender })
  },

  async login(email, password) {
    const data = await request('POST', '/account/login', { email, password })
    return {
      userId:  data.user_id,
      name:    data.account.name,
      email:   data.account.email,
      isstaff: data.account.isstaff || false,
      isadmin: data.account.isadmin || false,
    }
  },

  async getMe()                        { return request('GET',    '/account/me') },
  async getAccount(userId)            { return request('GET',    `/account/${userId}`) },
  async updateAccount(userId, data)   { return request('PUT',    `/account/${userId}`, data) },
  async deleteAccount(userId)         { return request('DELETE', `/account/${userId}`) },
  async getAllAccounts()               { return request('GET',    '/account') },

  async findEmail(name, phone)        { return request('POST', '/account/find-email', { name, phone }) },
  async resetPasswordVerify(name, email) {
    return request('POST', '/account/reset-password-verify', { name, email })
  },
  async resetPasswordComplete(userId, newpassword) {
    return request('POST', `/account/reset-password-complete?user_id=${userId}&newpassword=${encodeURIComponent(newpassword)}`)
  },

  async getUserMemos(userId)          { return request('GET',    `/memo/user/${userId}`) },
  async getMemo(memoId)               { return request('GET',    `/memo/${memoId}`) },
  async createMemo(userId, data)      { return request('POST',   `/memo/user/${userId}`, data) },
  async deleteMemo(memoId)            { return request('DELETE', `/memo/${memoId}`) },
  async getAllMemos()                  { return request('GET',    '/memo') },

  async deleteUserMemos(userId)       { return request('DELETE', `/memo/user/${userId}`) },
}
