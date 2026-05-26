import { useState } from 'react'
import { useNavigate, Link } from 'react-router-dom'
import { Auth } from '../auth'
import { API }  from '../api'

export default function DeleteAccountPage() {
  const navigate = useNavigate()
  const session  = Auth.getSession()

  const [agreed,  setAgreed]  = useState(false)
  const [alert,   setAlert]   = useState(null)
  const [loading, setLoading] = useState(false)

  async function handleDelete() {
    setLoading(true)
    setAlert(null)
    try {
      await API.deleteUserMemos(session.userId)
      await API.deleteAccount(session.userId)
      Auth.clearSession()
      navigate('/login')
    } catch (err) {
      setAlert(err.message)
      setLoading(false)
    }
  }

  return (
    <div className="page-center">
      <div className="card" style={{ maxWidth: 480 }}>
        <div className="card__logo">MYMO</div>
        <h1 className="card__title">계정 삭제</h1>

        <div className="alert alert--error is-show" style={{ marginBottom: 8 }}>
          <strong>주의:</strong> 계정을 삭제하면 모든 데이터가 영구적으로 삭제됩니다.
        </div>

        <ul style={{ fontSize: '0.85rem', color: '#374151', lineHeight: 1.7, margin: '0 0 20px', paddingLeft: 20 }}>
          <li>작성한 메모가 모두 삭제됩니다.</li>
          <li>계정 정보(이름, 이메일, 전화번호 등)가 삭제됩니다.</li>
          <li>삭제된 데이터는 복구할 수 없습니다.</li>
          <li>이 작업은 되돌릴 수 없습니다.</li>
        </ul>

        {alert && <div className="alert is-show alert--error">{alert}</div>}

        <label style={{ display:'flex', alignItems:'flex-start', gap:10, fontSize:'0.85rem', cursor:'pointer', marginBottom:20, lineHeight:1.5 }}>
          <input type="checkbox" checked={agreed} onChange={e => setAgreed(e.target.checked)}
            style={{ width:15, height:15, marginTop:2, accentColor:'var(--c-error)', flexShrink:0 }} />
          위 내용을 모두 확인했으며, 계정 및 모든 데이터의 영구 삭제에 동의합니다.
        </label>

        <button className="btn btn--danger" disabled={!agreed || loading} onClick={handleDelete}>
          {loading ? '삭제 중...' : '계정 삭제'}
        </button>

        <div className="link-row" style={{ marginTop: 16 }}>
          <Link to="/mypage">← 마이페이지로 돌아가기</Link>
        </div>
      </div>
    </div>
  )
}
