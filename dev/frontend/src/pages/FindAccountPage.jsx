import { useState } from 'react'
import { Link } from 'react-router-dom'
import { API } from '../api'

function fmtPhone(v) {
  v = v.replace(/\D/g, '')
  if (v.length > 3 && v.length <= 7) return v.slice(0,3) + '-' + v.slice(3)
  if (v.length > 7)                  return v.slice(0,3) + '-' + v.slice(3,7) + '-' + v.slice(7,11)
  return v
}

export default function FindAccountPage() {
  const [tab, setTab] = useState('email')

  // ── 이메일 찾기
  const [feForm,    setFeForm]    = useState({ name:'', phone:'' })
  const [feErrors,  setFeErrors]  = useState({})
  const [feAlert,   setFeAlert]   = useState(null)
  const [feResult,  setFeResult]  = useState(null)
  const [feLoading, setFeLoading] = useState(false)

  async function handleFindEmail(e) {
    e.preventDefault()
    const errs = {}
    if (!feForm.name)  errs.name  = '이름을 입력해주세요.'
    if (!feForm.phone) errs.phone = '전화번호를 입력해주세요.'
    if (Object.keys(errs).length) { setFeErrors(errs); return }
    setFeErrors({})
    setFeLoading(true)
    setFeAlert(null)
    setFeResult(null)
    try {
      const email = await API.findEmail(feForm.name, feForm.phone)
      setFeResult(email)
    } catch (err) {
      setFeAlert(err.message)
    } finally {
      setFeLoading(false)
    }
  }

  // ── 비밀번호 재설정
  const [step,       setStep]      = useState(1)
  const [resetUserId, setResetUserId] = useState(null)
  const [pvForm,     setPvForm]    = useState({ name:'', email:'' })
  const [pvErrors,   setPvErrors]  = useState({})
  const [pvAlert,    setPvAlert]   = useState(null)
  const [pvLoading,  setPvLoading] = useState(false)
  const [pwForm,     setPwForm]    = useState({ newPw:'', confirm:'' })
  const [pwErrors,   setPwErrors]  = useState({})
  const [pwAlert,    setPwAlert]   = useState(null)
  const [pwLoading,  setPwLoading] = useState(false)

  async function handleVerify(e) {
    e.preventDefault()
    const errs = {}
    if (!pvForm.name)  errs.name  = '이름을 입력해주세요.'
    if (!pvForm.email) errs.email = '이메일을 입력해주세요.'
    if (Object.keys(errs).length) { setPvErrors(errs); return }
    setPvErrors({})
    setPvLoading(true)
    setPvAlert(null)
    try {
      const res = await API.resetPasswordVerify(pvForm.name, pvForm.email)
      setResetUserId(res.user_id)
      setStep(2)
    } catch (err) {
      setPvAlert(err.message)
    } finally {
      setPvLoading(false)
    }
  }

  async function handleReset(e) {
    e.preventDefault()
    const errs = {}
    if (!pwForm.newPw || pwForm.newPw.length < 8) errs.newPw   = '비밀번호를 8자 이상 입력해주세요.'
    if (pwForm.newPw !== pwForm.confirm)           errs.confirm = '비밀번호가 일치하지 않습니다.'
    if (Object.keys(errs).length) { setPwErrors(errs); return }
    setPwErrors({})
    setPwLoading(true)
    setPwAlert(null)
    try {
      await API.resetPasswordComplete(resetUserId, pwForm.newPw)
      setPwAlert({ msg: '비밀번호가 변경됐습니다. 로그인 페이지로 이동합니다.', type: 'success' })
      setTimeout(() => window.location.href = '/login', 1500)
    } catch (err) {
      setPwAlert({ msg: err.message, type: 'error' })
    } finally {
      setPwLoading(false)
    }
  }

  return (
    <div className="page-center">
      <div className="card">
        <div className="card__logo">MYMO</div>
        <h1 className="card__title">계정 찾기</h1>

        <div className="tabs">
          <button className={`tab-btn${tab === 'email' ? ' is-active' : ''}`} onClick={() => setTab('email')}>이메일 찾기</button>
          <button className={`tab-btn${tab === 'pw'    ? ' is-active' : ''}`} onClick={() => setTab('pw')}>비밀번호 재설정</button>
        </div>

        {/* ── 이메일 찾기 */}
        {tab === 'email' && (
          <div>
            {feAlert && <div className="alert is-show alert--error">{feAlert}</div>}
            {feResult && (
              <div className="result-box is-show">
                <div className="result-box__label">가입된 이메일</div>
                <div className="result-box__value">{feResult}</div>
              </div>
            )}
            <form onSubmit={handleFindEmail} noValidate>
              <div className="form-group">
                <label className="form-label" htmlFor="feName">이름 <span className="req">*</span></label>
                <input className={`form-input${feErrors.name ? ' is-error' : ''}`}
                  type="text" id="feName" placeholder="홍길동"
                  value={feForm.name} onChange={e => setFeForm(f => ({ ...f, name: e.target.value }))} />
                {feErrors.name && <span className="form-error is-show">{feErrors.name}</span>}
              </div>
              <div className="form-group">
                <label className="form-label" htmlFor="fePhone">전화번호 <span className="req">*</span></label>
                <input className={`form-input${feErrors.phone ? ' is-error' : ''}`}
                  type="tel" id="fePhone" placeholder="010-0000-0000" maxLength={13}
                  value={feForm.phone}
                  onChange={e => setFeForm(f => ({ ...f, phone: fmtPhone(e.target.value) }))} />
                {feErrors.phone && <span className="form-error is-show">{feErrors.phone}</span>}
              </div>
              <button className="btn btn--primary mt-8" type="submit" disabled={feLoading}>
                {feLoading ? '조회 중...' : '이메일 찾기'}
              </button>
            </form>
          </div>
        )}

        {/* ── 비밀번호 재설정 */}
        {tab === 'pw' && (
          <div>
            {step === 1 && (
              <>
                {pvAlert && <div className="alert is-show alert--error">{pvAlert}</div>}
                <form onSubmit={handleVerify} noValidate>
                  <div className="form-group">
                    <label className="form-label" htmlFor="pvName">이름 <span className="req">*</span></label>
                    <input className={`form-input${pvErrors.name ? ' is-error' : ''}`}
                      type="text" id="pvName" placeholder="홍길동"
                      value={pvForm.name} onChange={e => setPvForm(f => ({ ...f, name: e.target.value }))} />
                    {pvErrors.name && <span className="form-error is-show">{pvErrors.name}</span>}
                  </div>
                  <div className="form-group">
                    <label className="form-label" htmlFor="pvEmail">이메일 <span className="req">*</span></label>
                    <input className={`form-input${pvErrors.email ? ' is-error' : ''}`}
                      type="email" id="pvEmail" placeholder="example@email.com"
                      value={pvForm.email} onChange={e => setPvForm(f => ({ ...f, email: e.target.value }))} />
                    {pvErrors.email && <span className="form-error is-show">{pvErrors.email}</span>}
                  </div>
                  <button className="btn btn--primary mt-8" type="submit" disabled={pvLoading}>
                    {pvLoading ? '확인 중...' : '본인 확인'}
                  </button>
                </form>
              </>
            )}
            {step === 2 && (
              <>
                {pwAlert && <div className={`alert is-show alert--${pwAlert.type}`}>{pwAlert.msg}</div>}
                <form onSubmit={handleReset} noValidate>
                  <div className="form-group">
                    <label className="form-label" htmlFor="newPw">새 비밀번호 <span className="req">*</span></label>
                    <input className={`form-input${pwErrors.newPw ? ' is-error' : ''}`}
                      type="password" id="newPw" placeholder="8자 이상"
                      value={pwForm.newPw} onChange={e => setPwForm(f => ({ ...f, newPw: e.target.value }))} />
                    {pwErrors.newPw && <span className="form-error is-show">{pwErrors.newPw}</span>}
                  </div>
                  <div className="form-group">
                    <label className="form-label" htmlFor="newPwConfirm">비밀번호 확인 <span className="req">*</span></label>
                    <input className={`form-input${pwErrors.confirm ? ' is-error' : ''}`}
                      type="password" id="newPwConfirm" placeholder="비밀번호 재입력"
                      value={pwForm.confirm} onChange={e => setPwForm(f => ({ ...f, confirm: e.target.value }))} />
                    {pwErrors.confirm && <span className="form-error is-show">{pwErrors.confirm}</span>}
                  </div>
                  <button className="btn btn--primary mt-8" type="submit" disabled={pwLoading}>
                    {pwLoading ? '변경 중...' : '비밀번호 변경'}
                  </button>
                </form>
              </>
            )}
          </div>
        )}

        <div className="link-row">
          <Link to="/login">← 로그인으로 돌아가기</Link>
        </div>
      </div>
    </div>
  )
}
