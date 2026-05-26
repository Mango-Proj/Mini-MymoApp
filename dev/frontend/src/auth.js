const KEY = 'mymo_session'

export const Auth = {
  getSession() {
    try { return JSON.parse(localStorage.getItem(KEY)) } catch { return null }
  },
  setSession(data) {
    localStorage.setItem(KEY, JSON.stringify(data))
  },
  clearSession() {
    localStorage.removeItem(KEY)
  },
  isLoggedIn() {
    return !!this.getSession()
  },
}
