import { useState } from 'react'
import { Link, useNavigate, Navigate } from 'react-router-dom'
import { Auth } from '../auth'
import { API }  from '../api'

function fmtPhone(v) {
  v = v.replace(/\D/g, '')
  if (v.length > 3 && v.length <= 7) return v.slice(0,3) + '-' + v.slice(3)
  if (v.length > 7)                  return v.slice(0,3) + '-' + v.slice(3,7) + '-' + v.slice(7,11)
  return v
}

export default function SignupPage() {
  const navigate = useNavigate()
  if (Auth.isLoggedIn()) return <Navigate to="/" replace />

  const [form,    setForm]    = useState({ name:'', email:'', password:'', phone:'', gender:'' })
  const [errors,  setErrors]  = useState({})
  const [alert,   setAlert]   = useState(null)
  const [loading, setLoading] = useState(false)

  function setField(key, val) { setForm(f => ({ ...f, [key]: val })) }

  async function handleSubmit(e) {
    e.preventDefault()
    const { name, email, password, phone, gender } = form
    const errs = {}
    if (!name || name.length < 2)                             errs.name     = '이름을 2자 이상 입력해주세요.'
    if (!email || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) errs.email    = '올바른 이메일을 입력해주세요.'
    if (!password || password.length < 8)                    errs.password = '비밀번호를 8자 이상 입력해주세요.'
    if (!phone || !/^010-\d{4}-\d{4}$/.test(phone))          errs.phone    = '올바른 전화번호를 입력해주세요. (010-XXXX-XXXX)'
    if (Object.keys(errs).length) { setErrors(errs); return }
    setErrors({})
    setLoading(true)
    setAlert(null)
    try {
      await API.signup(name, email, password, phone, gender)
      setAlert({ msg: '가입이 완료됐습니다! 로그인 페이지로 이동합니다.', type: 'success' })
      setTimeout(() => navigate('/login'), 1500)
    } catch (err) {
      setAlert({ msg: err.message, type: 'error' })
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="page-center">
      <div className="card" style={{ maxWidth: 480 }}>
        <div className="card__logo">MYMO</div>
        <h1 className="card__title">회원가입</h1>
        <p className="card__sub">새 계정을 만드세요.</p>

        {alert && <div className={`alert is-show alert--${alert.type}`}>{alert.msg}</div>}

        <form onSubmit={handleSubmit} noValidate>
          <div className="form-group">
            <label className="form-label" htmlFor="name">이름 <span className="req">*</span></label>
            <input className={`form-input${errors.name ? ' is-error' : ''}`}
              type="text" id="name" placeholder="홍길동" autoComplete="name"
              value={form.name} onChange={e => setField('name', e.target.value)} />
            {errors.name && <span className="form-error is-show">{errors.name}</span>}
          </div>
          <div className="form-group">
            <label className="form-label" htmlFor="email">이메일 <span className="req">*</span></label>
            <input className={`form-input${errors.email ? ' is-error' : ''}`}
              type="email" id="email" placeholder="example@email.com" autoComplete="email"
              value={form.email} onChange={e => setField('email', e.target.value)} />
            {errors.email && <span className="form-error is-show">{errors.email}</span>}
          </div>
          <div className="form-group">
            <label className="form-label" htmlFor="password">비밀번호 <span className="req">*</span></label>
            <input className={`form-input${errors.password ? ' is-error' : ''}`}
              type="password" id="password" placeholder="8자 이상" autoComplete="new-password"
              value={form.password} onChange={e => setField('password', e.target.value)} />
            <span className="form-hint">8자 이상 입력해주세요.</span>
            {errors.password && <span className="form-error is-show">{errors.password}</span>}
          </div>
          <div className="form-group">
            <label className="form-label" htmlFor="phone">전화번호 <span className="req">*</span></label>
            <input className={`form-input${errors.phone ? ' is-error' : ''}`}
              type="tel" id="phone" placeholder="010-0000-0000" maxLength={13}
              value={form.phone}
              onChange={e => setField('phone', fmtPhone(e.target.value))} />
            {errors.phone && <span className="form-error is-show">{errors.phone}</span>}
          </div>
          <div className="form-group">
            <label className="form-label" htmlFor="gender">성별</label>
            <select className="form-select" id="gender"
              value={form.gender} onChange={e => setField('gender', e.target.value)}>
              <option value="">선택 안 함</option>
              <option value="male">남성</option>
              <option value="female">여성</option>
              <option value="other">기타</option>
            </select>
          </div>
          <button className="btn btn--primary mt-8" type="submit" disabled={loading}>
            {loading ? '처리 중...' : '가입하기'}
          </button>
        </form>

        <div className="link-row">
          <Link to="/login">이미 계정이 있으신가요? 로그인</Link>
        </div>
      </div>
    </div>
  )
}
