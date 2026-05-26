import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { Auth } from '../auth'
import { API }  from '../api'

const TYPE_LABEL   = { event: '이벤트', todo: '할일', diary: '일기' }
const GENDER_LABEL = { male: '남성', female: '여성', other: '기타' }

function pad(n) { return String(n).padStart(2, '0') }
function esc(s) { return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;') }

export default function AdminPage() {
  const navigate = useNavigate()
  const session  = Auth.getSession()

  const [tab,          setTab]         = useState('memos')
  const [allMemos,     setAllMemos]    = useState([])
  const [allAccounts,  setAllAccounts] = useState([])
  const [accountMap,   setAccountMap]  = useState({})
  const [isAdminUser,  setIsAdminUser] = useState(false)
  const [isLoading,    setIsLoading]   = useState(true)
  const [error,        setError]       = useState(null)

  useEffect(() => {
    async function init() {
      // 권한 검증
      let acct
      try {
        const res = await API.getAccount(session.userId)
        acct = res.account
      } catch {
        navigate('/login')
        return
      }
      if (!acct.isstaff && !acct.isadmin) { navigate('/'); return }
      setIsAdminUser(!!acct.isadmin)

      // 데이터 로드
      try {
        const [memRes, acctRes] = await Promise.all([API.getAllMemos(), API.getAllAccounts()])
        const memos    = memRes.data     || []
        const accounts = acctRes.account || []
        const map = {}
        accounts.forEach(a => { map[a.id] = a })
        setAllMemos(memos)
        setAllAccounts(accounts)
        setAccountMap(map)
      } catch (e) {
        setError('데이터를 불러오지 못했습니다.')
      } finally {
        setIsLoading(false)
      }
    }
    init()
  }, [])

  const sortedMemos = [...allMemos].sort((a, b) => {
    const da = new Date(a.year, a.month - 1, a.day)
    const db = new Date(b.year, b.month - 1, b.day)
    return db - da
  })

  return (
    <>
      <nav className="topbar">
        <span className="topbar__logo">MYMO</span>
        <span className="topbar__spacer" />
        <button className="topbar__btn" onClick={() => navigate('/')}>홈</button>
        <button className="topbar__btn" onClick={() => navigate('/mypage')}>마이페이지</button>
        <button className="topbar__btn" onClick={() => { Auth.clearSession(); navigate('/login') }}>로그아웃</button>
      </nav>

      <main className="page" style={{ maxWidth: 1100 }}>
        <div className="page-header">
          <h1 className="page-title">
            관리자 페이지
            <span className="admin-badge">{isAdminUser ? 'Admin' : 'Staff'}</span>
          </h1>
        </div>

        <div className="view-switcher">
          <button className={`vsw-btn${tab === 'memos' ? ' is-active' : ''}`} onClick={() => setTab('memos')}>
            전체 메모
          </button>
          {isAdminUser && (
            <button className={`vsw-btn${tab === 'accounts' ? ' is-active' : ''}`} onClick={() => setTab('accounts')}>
              계정 목록
            </button>
          )}
        </div>

        {isLoading ? (
          <div className="state-msg">불러오는 중...</div>
        ) : error ? (
          <div className="state-msg"><strong>오류</strong>{error}</div>
        ) : tab === 'memos' ? (
          <MemosTab memos={sortedMemos} accountMap={accountMap} />
        ) : (
          <AccountsTab accounts={allAccounts} isAdmin={isAdminUser} />
        )}
      </main>
    </>
  )
}

function MemosTab({ memos, accountMap }) {
  if (!memos.length) return <div className="state-msg"><strong>메모 없음</strong>등록된 메모가 없습니다.</div>
  return (
    <>
      <div className="tbl-wrap">
        <table className="admin-tbl">
          <thead>
            <tr><th>날짜</th><th>유형</th><th>제목</th><th>작성자</th></tr>
          </thead>
          <tbody>
            {memos.map((m, i) => {
              const dateStr = `${m.year}.${pad(m.month)}.${pad(m.day)}`
              const author  = accountMap[m.user_id] ? accountMap[m.user_id].name : `#${m.user_id}`
              return (
                <tr key={i}>
                  <td className="a-c-date">{dateStr}</td>
                  <td className="a-c-type"><span className={`badge badge--${m.type}`}>{TYPE_LABEL[m.type] || m.type}</span></td>
                  <td className="a-c-subj">{m.subject}</td>
                  <td className="a-c-author">{author}</td>
                </tr>
              )
            })}
          </tbody>
        </table>
      </div>
      <p className="tbl-footer">총 {memos.length}개</p>
    </>
  )
}

function AccountsTab({ accounts, isAdmin }) {
  if (!isAdmin) {
    return (
      <div className="state-msg forbidden">
        <div className="forbidden__title">접근 권한 없음</div>
        <div className="forbidden__desc">계정 목록은 관리자(Admin)만 볼 수 있습니다.</div>
      </div>
    )
  }
  if (!accounts.length) return <div className="state-msg"><strong>계정 없음</strong>등록된 계정이 없습니다.</div>
  return (
    <>
      <div className="tbl-wrap">
        <table className="admin-tbl">
          <thead>
            <tr><th>ID</th><th>이름</th><th>이메일</th><th>전화번호</th><th>성별</th><th>Staff</th><th>Admin</th><th>가입일</th></tr>
          </thead>
          <tbody>
            {accounts.map(a => {
              const joinDate = a.created
                ? new Date(a.created * 1000).toLocaleDateString('ko-KR', { year:'numeric', month:'2-digit', day:'2-digit' })
                : '-'
              return (
                <tr key={a.id}>
                  <td className="a-c-id">{a.id}</td>
                  <td className="a-c-name">{a.name}</td>
                  <td className="a-c-email">{a.email}</td>
                  <td className="a-c-phone">{a.phone || '-'}</td>
                  <td>{GENDER_LABEL[a.gender] || '-'}</td>
                  <td className="a-c-role"><span className={`badge badge--${a.isstaff ? 'yes' : 'no'}`}>{a.isstaff ? 'Y' : 'N'}</span></td>
                  <td className="a-c-role"><span className={`badge badge--${a.isadmin ? 'yes' : 'no'}`}>{a.isadmin ? 'Y' : 'N'}</span></td>
                  <td className="a-c-join">{joinDate}</td>
                </tr>
              )
            })}
          </tbody>
        </table>
      </div>
      <p className="tbl-footer">총 {accounts.length}명</p>
    </>
  )
}
