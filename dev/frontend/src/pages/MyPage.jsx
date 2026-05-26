import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { Auth } from '../auth'
import { API }  from '../api'

function fmtPhone(v) {
  v = v.replace(/\D/g, '')
  if (v.length > 3 && v.length <= 7) return v.slice(0,3) + '-' + v.slice(3)
  if (v.length > 7)                  return v.slice(0,3) + '-' + v.slice(3,7) + '-' + v.slice(7,11)
  return v
}

export default function MyPage() {
  const navigate = useNavigate()
  const session  = Auth.getSession()

  const [view,     setView]    = useState('menu')
  const [account,  setAccount] = useState(null)
  const [isAdmin,  setIsAdmin] = useState(false)

  // 정보 수정 form
  const [editPhone,  setEditPhone]  = useState('')
  const [editGender, setEditGender] = useState('')
  const [editAlert,  setEditAlert]  = useState(null)
  const [editLoading, setEditLoading] = useState(false)
  const [editPhoneErr, setEditPhoneErr] = useState(false)

  // 비밀번호 변경 form
  const [newPw,        setNewPw]        = useState('')
  const [newPwConfirm, setNewPwConfirm] = useState('')
  const [pwAlert,      setPwAlert]      = useState(null)
  const [pwLoading,    setPwLoading]    = useState(false)
  const [pwErrors,     setPwErrors]     = useState({})

  useEffect(() => {
    async function load() {
      try {
        const res  = await API.getAccount(session.userId)
        const acct = res.account
        setAccount(acct)
        setEditPhone(acct.phone  || '')
        setEditGender(acct.gender || '')
        setIsAdmin(acct.isstaff || acct.isadmin)
      } catch {
        Auth.clearSession()
        navigate('/login')
      }
    }
    load()
  }, [])

  async function handleEditSubmit(e) {
    e.preventDefault()
    if (editPhone && !/^010-\d{4}-\d{4}$/.test(editPhone)) { setEditPhoneErr(true); return }
    setEditPhoneErr(false)
    setEditLoading(true)
    setEditAlert(null)
    try {
      await API.updateAccount(session.userId, { phone: editPhone || null, gender: editGender || null })
      setEditAlert({ msg: '정보가 수정됐습니다.', type: 'success' })
      setAccount(a => ({ ...a, phone: editPhone, gender: editGender }))
    } catch (err) {
      setEditAlert({ msg: err.message, type: 'error' })
    } finally {
      setEditLoading(false)
    }
  }

  async function handlePwSubmit(e) {
    e.preventDefault()
    const errs = {}
    if (!newPw || newPw.length < 8)   errs.newPw   = '비밀번호를 8자 이상 입력해주세요.'
    if (newPw !== newPwConfirm)        errs.confirm = '비밀번호가 일치하지 않습니다.'
    if (Object.keys(errs).length) { setPwErrors(errs); return }
    setPwErrors({})
    setPwLoading(true)
    setPwAlert(null)
    try {
      await API.resetPasswordComplete(session.userId, newPw)
      setPwAlert({ msg: '비밀번호가 변경됐습니다.', type: 'success' })
      setNewPw(''); setNewPwConfirm('')
    } catch (err) {
      setPwAlert({ msg: err.message, type: 'error' })
    } finally {
      setPwLoading(false)
    }
  }

  return (
    <div className="page-center">
      <div className="card" style={{ maxWidth: 480 }}>
        <div className="card__logo">MYMO</div>

        {account && (
          <div className="profile">
            <div className="profile__avatar">{(account.name || '?')[0].toUpperCase()}</div>
            <div>
              <div className="profile__name">{account.name}</div>
              <div className="profile__email">{account.email}</div>
            </div>
          </div>
        )}

        {/* ── 메뉴 */}
        {view === 'menu' && (
          <div>
            <button className="back-btn" style={{ marginBottom: 16 }} onClick={() => navigate('/')}>← 홈으로</button>
            <button className="btn btn--outline" onClick={() => setView('edit')}>내 정보 수정</button>
            <button className="btn btn--outline" onClick={() => setView('pw')}>비밀번호 변경</button>
            {isAdmin && <button className="btn btn--primary" onClick={() => navigate('/admin')}>관리자 페이지</button>}
            <div className="divider" />
            <button className="btn btn--outline" onClick={() => { Auth.clearSession(); navigate('/login') }}>로그아웃</button>
            <button className="btn btn--danger"  onClick={() => navigate('/delete-account')}>계정 삭제</button>
          </div>
        )}

        {/* ── 정보 수정 */}
        {view === 'edit' && (
          <div>
            <button className="back-btn" onClick={() => { setEditAlert(null); setView('menu') }}>← 돌아가기</button>
            {editAlert && <div className={`alert is-show alert--${editAlert.type}`}>{editAlert.msg}</div>}
            <form onSubmit={handleEditSubmit} noValidate>
              <div className="form-group">
                <label className="form-label">이메일</label>
                <input className="form-input" type="email" value={account?.email || ''} disabled
                  style={{ background:'#f3f4f6', color:'#9ca3af' }} />
              </div>
              <div className="form-group">
                <label className="form-label" htmlFor="editPhone">전화번호</label>
                <input className={`form-input${editPhoneErr ? ' is-error' : ''}`}
                  type="tel" id="editPhone" placeholder="010-0000-0000" maxLength={13}
                  value={editPhone} onChange={e => setEditPhone(fmtPhone(e.target.value))} />
                {editPhoneErr && <span className="form-error is-show">올바른 전화번호를 입력해주세요.</span>}
              </div>
              <div className="form-group">
                <label className="form-label" htmlFor="editGender">성별</label>
                <select className="form-select" id="editGender" value={editGender} onChange={e => setEditGender(e.target.value)}>
                  <option value="">선택 안 함</option>
                  <option value="male">남성</option>
                  <option value="female">여성</option>
                  <option value="other">기타</option>
                </select>
              </div>
              <button className="btn btn--primary mt-8" type="submit" disabled={editLoading}>
                {editLoading ? '저장 중...' : '저장하기'}
              </button>
            </form>
          </div>
        )}

        {/* ── 비밀번호 변경 */}
        {view === 'pw' && (
          <div>
            <button className="back-btn" onClick={() => { setPwAlert(null); setPwErrors({}); setView('menu') }}>← 돌아가기</button>
            {pwAlert && <div className={`alert is-show alert--${pwAlert.type}`}>{pwAlert.msg}</div>}
            <form onSubmit={handlePwSubmit} noValidate>
              <div className="form-group">
                <label className="form-label" htmlFor="newPw">새 비밀번호 <span className="req">*</span></label>
                <input className={`form-input${pwErrors.newPw ? ' is-error' : ''}`}
                  type="password" id="newPw" placeholder="8자 이상" autoComplete="new-password"
                  value={newPw} onChange={e => setNewPw(e.target.value)} />
                {pwErrors.newPw && <span className="form-error is-show">{pwErrors.newPw}</span>}
              </div>
              <div className="form-group">
                <label className="form-label" htmlFor="newPwConfirm">비밀번호 확인 <span className="req">*</span></label>
                <input className={`form-input${pwErrors.confirm ? ' is-error' : ''}`}
                  type="password" id="newPwConfirm" placeholder="비밀번호 재입력" autoComplete="new-password"
                  value={newPwConfirm} onChange={e => setNewPwConfirm(e.target.value)} />
                {pwErrors.confirm && <span className="form-error is-show">{pwErrors.confirm}</span>}
              </div>
              <button className="btn btn--primary mt-8" type="submit" disabled={pwLoading}>
                {pwLoading ? '변경 중...' : '비밀번호 변경'}
              </button>
            </form>
          </div>
        )}
      </div>
    </div>
  )
}
