import { useState, useEffect, useCallback } from 'react'
import { useNavigate } from 'react-router-dom'
import { Auth } from '../auth'
import { API }  from '../api'

const TYPE_LABEL = { event: '이벤트', todo: '할일', diary: '일기' }
const DOW        = ['일', '월', '화', '수', '목', '금', '토']

function pad(n) { return String(n).padStart(2, '0') }
function esc(s) { return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;') }

function memosOn(memos, year, month, day) {
  const key = `${String(year).padStart(4,'0')}/${pad(month)}/${pad(day)}`
  return memos.filter(m => m.date === key)
}

// ── Table view
function TableView({ memos, onOpen }) {
  if (!memos.length) return <div className="state-msg"><strong>메모 없음</strong>아직 등록된 메모가 없습니다.</div>
  const sorted = [...memos].sort((a, b) => b.date.localeCompare(a.date))
  return (
    <div className="tbl-wrap">
      <table className="memo-tbl">
        <thead><tr><th>제목</th><th>유형</th><th>날짜</th></tr></thead>
        <tbody>
          {sorted.map(m => (
            <tr key={m.id} onClick={() => onOpen(m.id)}>
              <td className="c-subj">{m.subject}</td>
              <td className="c-type"><span className={`badge badge--${m.type}`}>{TYPE_LABEL[m.type] || m.type}</span></td>
              <td className="c-date">{m.date.replace(/\//g, '.')}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}

// ── Month view
function MonthView({ memos, calDate, onCalDate, onOpen }) {
  const year   = calDate.getFullYear()
  const month  = calDate.getMonth()
  const today  = new Date()
  const firstDow    = new Date(year, month, 1).getDay()
  const daysInMonth = new Date(year, month + 1, 0).getDate()
  const prevDays    = new Date(year, month, 0).getDate()
  const trailing    = (7 - ((firstDow + daysInMonth) % 7)) % 7

  return (
    <>
      <div className="cal-nav">
        <button className="cal-nav__btn" onClick={() => onCalDate(new Date(year, month - 1, 1))}>&#8249;</button>
        <div className="cal-nav__title">{year}년 {month + 1}월</div>
        <button className="cal-nav__btn" onClick={() => onCalDate(new Date(year, month + 1, 1))}>&#8250;</button>
      </div>
      <div className="month-wrap">
        <div className="month-dow-row">{DOW.map(d => <div key={d} className="month-dow">{d}</div>)}</div>
        <div className="month-body">
          {Array.from({ length: firstDow }, (_, i) => (
            <div key={`p${i}`} className="m-cell m-cell--other">
              <div className="m-num">{prevDays - firstDow + 1 + i}</div>
            </div>
          ))}
          {Array.from({ length: daysInMonth }, (_, i) => {
            const d = i + 1
            const isToday = today.getFullYear() === year && today.getMonth() === month && today.getDate() === d
            const dayMemos = memosOn(memos, year, month + 1, d)
            return (
              <div key={d} className={`m-cell${isToday ? ' m-cell--today' : ''}`}>
                <div className="m-num">{d}</div>
                {dayMemos.map(m => (
                  <span key={m.id} className={`m-chip m-chip--${m.type}`} onClick={() => onOpen(m.id)}>{m.subject}</span>
                ))}
              </div>
            )
          })}
          {Array.from({ length: trailing }, (_, i) => (
            <div key={`n${i}`} className="m-cell m-cell--other"><div className="m-num">{i + 1}</div></div>
          ))}
        </div>
      </div>
    </>
  )
}

// ── Week view
function WeekView({ memos, calDate, onCalDate, onOpen }) {
  const today = new Date()
  const dow   = calDate.getDay()
  const diff  = calDate.getDate() - dow + (dow === 0 ? -6 : 1)
  const monday = new Date(calDate.getFullYear(), calDate.getMonth(), diff)
  const days  = Array.from({ length: 7 }, (_, i) => { const d = new Date(monday); d.setDate(monday.getDate() + i); return d })
  const fmt   = d => `${d.getFullYear()}.${pad(d.getMonth()+1)}.${pad(d.getDate())}`

  return (
    <>
      <div className="cal-nav">
        <button className="cal-nav__btn" onClick={() => { const d = new Date(calDate); d.setDate(d.getDate()-7); onCalDate(d) }}>&#8249;</button>
        <div className="cal-nav__title">{fmt(days[0])} - {fmt(days[6])}</div>
        <button className="cal-nav__btn" onClick={() => { const d = new Date(calDate); d.setDate(d.getDate()+7); onCalDate(d) }}>&#8250;</button>
      </div>
      <div className="week-wrap">
        {days.map(d => {
          const isToday   = d.toDateString() === today.toDateString()
          const dayMemos  = memosOn(memos, d.getFullYear(), d.getMonth() + 1, d.getDate())
          return (
            <div key={d.toISOString()} className={`w-col${isToday ? ' w-col--today' : ''}`}>
              <div className="w-col__head">
                <span className="w-col__dow">{DOW[d.getDay()]}</span>
                <span className="w-col__day-num">{d.getDate()}</span>
              </div>
              <div className="w-col__body">
                {dayMemos.map(m => (
                  <span key={m.id} className={`w-chip w-chip--${m.type}`} onClick={() => onOpen(m.id)}>{m.subject}</span>
                ))}
              </div>
            </div>
          )
        })}
      </div>
    </>
  )
}

// ── Detail modal
function DetailModal({ memo, onClose }) {
  useEffect(() => {
    function onKey(e) { if (e.key === 'Escape') onClose() }
    document.addEventListener('keydown', onKey)
    return () => document.removeEventListener('keydown', onKey)
  }, [onClose])

  if (!memo) return null
  return (
    <div className="mo-overlay is-open" onClick={e => { if (e.target === e.currentTarget) onClose() }}>
      <div className="mo-box">
        <div className="mo-head">
          <div className="mo-title">{memo.loading ? '불러오는 중...' : memo.subject}</div>
          <button className="mo-close" onClick={onClose}>✕</button>
        </div>
        {!memo.loading && (
          <>
            <div className="mo-meta">
              <span className={`badge badge--${memo.type}`}>{TYPE_LABEL[memo.type] || memo.type}</span>
              <span className="mo-date">{memo.year}.{pad(memo.month)}.{pad(memo.day)}</span>
            </div>
            <div className={`mo-body${!memo.content ? ' mo-body--empty' : ''}`}>
              {memo.content || '내용 없음'}
            </div>
          </>
        )}
      </div>
    </div>
  )
}

// ── Create modal
function CreateModal({ onClose, onCreated, userId }) {
  const today = new Date()
  const todayStr = `${today.getFullYear()}-${pad(today.getMonth()+1)}-${pad(today.getDate())}`
  const [form,    setForm]    = useState({ memotype:'event', date: todayStr, subject:'', content:'' })
  const [errors,  setErrors]  = useState({})
  const [alert,   setAlert]   = useState(null)
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    function onKey(e) { if (e.key === 'Escape') onClose() }
    document.addEventListener('keydown', onKey)
    return () => document.removeEventListener('keydown', onKey)
  }, [onClose])

  function setField(k, v) { setForm(f => ({ ...f, [k]: v })) }

  async function handleSubmit(e) {
    e.preventDefault()
    const errs = {}
    if (!form.date)             errs.date    = '날짜를 선택해주세요.'
    if (!form.subject.trim())   errs.subject = '제목을 입력해주세요.'
    if (Object.keys(errs).length) { setErrors(errs); return }
    setErrors({})
    setLoading(true)
    setAlert(null)
    const [year, month, day] = form.date.split('-').map(Number)
    try {
      await API.createMemo(userId, { memotype: form.memotype, subject: form.subject.trim(), content: form.content, year, month, day })
      onCreated()
    } catch (err) {
      setAlert(err.message)
      setLoading(false)
    }
  }

  return (
    <div className="mo-overlay is-open" onClick={e => { if (e.target === e.currentTarget) onClose() }}>
      <div className="mo-box">
        <div className="mo-head" style={{ paddingBottom: 16, borderBottom: '1px solid #f3f4f6' }}>
          <div className="mo-title">새 메모</div>
          <button className="mo-close" onClick={onClose}>✕</button>
        </div>
        <form onSubmit={handleSubmit} noValidate>
          <div style={{ padding: '16px 20px 0' }}>
            {alert && <div className="alert is-show alert--error">{alert}</div>}
            <div className="form-group">
              <label className="form-label" htmlFor="crType">유형 <span className="req">*</span></label>
              <select className="form-select" id="crType" value={form.memotype} onChange={e => setField('memotype', e.target.value)}>
                <option value="event">이벤트</option>
                <option value="todo">할일</option>
                <option value="diary">일기</option>
              </select>
            </div>
            <div className="form-group">
              <label className="form-label" htmlFor="crDate">날짜 <span className="req">*</span></label>
              <input className={`form-input${errors.date ? ' is-error' : ''}`}
                type="date" id="crDate" value={form.date} onChange={e => setField('date', e.target.value)} />
              {errors.date && <span className="form-error is-show">{errors.date}</span>}
            </div>
            <div className="form-group">
              <label className="form-label" htmlFor="crSubject">제목 <span className="req">*</span></label>
              <input className={`form-input${errors.subject ? ' is-error' : ''}`}
                type="text" id="crSubject" placeholder="메모 제목을 입력하세요" maxLength={100}
                value={form.subject} onChange={e => setField('subject', e.target.value)} />
              {errors.subject && <span className="form-error is-show">{errors.subject}</span>}
            </div>
            <div className="form-group">
              <label className="form-label" htmlFor="crContent">내용</label>
              <textarea className="form-textarea" id="crContent" placeholder="내용을 입력하세요"
                value={form.content} onChange={e => setField('content', e.target.value)} />
            </div>
          </div>
          <div className="cr-footer">
            <button type="button" className="btn btn--outline" onClick={onClose}>취소</button>
            <button type="submit" className="btn btn--primary" disabled={loading}>{loading ? '저장 중...' : '저장'}</button>
          </div>
        </form>
      </div>
    </div>
  )
}

// ── Main page
export default function HomePage() {
  const navigate = useNavigate()
  const session  = Auth.getSession()

  const [memos,       setMemos]       = useState([])
  const [view,        setView]        = useState('table')
  const [calDate,     setCalDate]     = useState(new Date())
  const [isLoading,   setIsLoading]   = useState(true)
  const [detailMemo,  setDetailMemo]  = useState(null)
  const [showDetail,  setShowDetail]  = useState(false)
  const [showCreate,  setShowCreate]  = useState(false)

  const load = useCallback(async () => {
    setIsLoading(true)
    try {
      const res = await API.getUserMemos(session.userId)
      setMemos(res.data || [])
    } catch {
      setMemos([])
    } finally {
      setIsLoading(false)
    }
  }, [session?.userId])

  useEffect(() => { load() }, [load])

  async function openMemo(id) {
    setDetailMemo({ loading: true })
    setShowDetail(true)
    try {
      const m = await API.getMemo(id)
      setDetailMemo(m)
    } catch {
      setDetailMemo({ loading: false, subject: '오류', content: '메모를 불러오지 못했습니다.', type: 'diary', year: 0, month: 1, day: 1 })
    }
  }

  function handleCreated() {
    setShowCreate(false)
    load()
  }

  return (
    <>
      <nav className="topbar">
        <span className="topbar__logo">MYMO</span>
        <span className="topbar__spacer" />
        <button className="topbar__btn topbar__btn--active">홈</button>
        <button className="topbar__btn" onClick={() => navigate('/mypage')}>마이페이지</button>
        <button className="topbar__btn" onClick={() => { Auth.clearSession(); navigate('/login') }}>로그아웃</button>
      </nav>

      <main className="page">
        <div className="page-header">
          <h1 className="page-title">내 메모{!isLoading && <span className="page-count">({memos.length}개)</span>}</h1>
          <button className="btn-add" onClick={() => setShowCreate(true)}>＋ 새 메모</button>
        </div>

        <div className="view-switcher">
          {['table','month','week'].map(v => (
            <button key={v} className={`vsw-btn${view === v ? ' is-active' : ''}`} onClick={() => setView(v)}>
              {v === 'table' ? '목록' : v === 'month' ? '월별' : '주별'}
            </button>
          ))}
        </div>

        {isLoading ? (
          <div className="state-msg">불러오는 중...</div>
        ) : view === 'table' ? (
          <TableView memos={memos} onOpen={openMemo} />
        ) : view === 'month' ? (
          <MonthView memos={memos} calDate={calDate} onCalDate={setCalDate} onOpen={openMemo} />
        ) : (
          <WeekView memos={memos} calDate={calDate} onCalDate={setCalDate} onOpen={openMemo} />
        )}
      </main>

      {showDetail && <DetailModal memo={detailMemo} onClose={() => setShowDetail(false)} />}
      {showCreate && <CreateModal userId={session.userId} onClose={() => setShowCreate(false)} onCreated={handleCreated} />}
    </>
  )
}
