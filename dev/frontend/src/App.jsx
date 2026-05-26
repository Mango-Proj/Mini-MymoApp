import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom'
import { Auth } from './auth'
import LoginPage        from './pages/LoginPage'
import SignupPage       from './pages/SignupPage'
import FindAccountPage  from './pages/FindAccountPage'
import HomePage         from './pages/HomePage'
import MyPage           from './pages/MyPage'
import DeleteAccountPage from './pages/DeleteAccountPage'
import AdminPage        from './pages/AdminPage'

function Private({ children }) {
  return Auth.isLoggedIn() ? children : <Navigate to="/login" replace />
}

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/login"          element={<LoginPage />} />
        <Route path="/signup"         element={<SignupPage />} />
        <Route path="/find-account"   element={<FindAccountPage />} />
        <Route path="/"               element={<Private><HomePage /></Private>} />
        <Route path="/mypage"         element={<Private><MyPage /></Private>} />
        <Route path="/delete-account" element={<Private><DeleteAccountPage /></Private>} />
        <Route path="/admin"          element={<Private><AdminPage /></Private>} />
        <Route path="*"               element={<Navigate to="/" replace />} />
      </Routes>
    </BrowserRouter>
  )
}
