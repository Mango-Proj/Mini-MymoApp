import { useState } from 'react'
import { Link, useNavigate, Navigate } from 'react-router-dom'
import { Auth } from '../auth'
import { API }  from '../api'

export default function LoginPage() {
  const navigate = useNavigate()
  if (Auth.isLoggedIn()) return <Navigate to="/" replace />

  const [email,    setEmail]    = useState('')
  const [password, setPassword] = useState('')
  const [errors,   setErrors]   = useState({})
  const [alert,    setAlert]    = useState(null)
  const [loading,  setLoading]  = useState(false)

  async function handleSubmit(e) {
    e.preventDefault()
    const errs = {}
    if (!email || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) errs.email = '올바른 이메일을 입력해주세요.'
    if (!password) errs.password = '비밀번호를 입력해주세요.'
    if (Object.keys(errs).length) { setErrors(errs); return }
    setErrors({})
    setLoading(true)
    setAlert(null)
    try {
      const session = await API.login(email, password)
      Auth.setSession(session)
      navigate('/')
    } catch (err) {
      setAlert(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="page-center">
      <div className="card">
        <div className="card__logo">MYMO</div>
        <h1 className="card__title">로그인</h1>
        <p className="card__sub">계정에 로그인하세요.</p>

        {alert && <div className="alert is-show alert--error">{alert}</div>}

        <form onSubmit={handleSubmit} noValidate>
          <div className="form-group">
            <label className="form-label" htmlFor="email">이메일 <span className="req">*</span></label>
            <input className={`form-input${errors.email ? ' is-error' : ''}`}
              type="email" id="email" placeholder="example@email.com" autoComplete="email"
              value={email} onChange={e => setEmail(e.target.value)} />
            {errors.email && <span className="form-error is-show">{errors.email}</span>}
          </div>
          <div className="form-group">
            <label className="form-label" htmlFor="password">비밀번호 <span className="req">*</span></label>
            <input className={`form-input${errors.password ? ' is-error' : ''}`}
              type="password" id="password" placeholder="비밀번호 입력" autoComplete="current-password"
              value={password} onChange={e => setPassword(e.target.value)} />
            {errors.password && <span className="form-error is-show">{errors.password}</span>}
          </div>
          <button className="btn btn--primary mt-8" type="submit" disabled={loading}>
            {loading ? '로그인 중...' : '로그인'}
          </button>
        </form>

        <div className="link-row">
          <Link to="/signup">회원가입</Link>
          <Link to="/find-account">이메일 / 비밀번호 찾기</Link>
        </div>
      </div>
    </div>
  )
}
