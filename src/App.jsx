import React from 'react';
import { BrowserRouter, Routes, Route, Navigate, useNavigate } from 'react-router-dom';
import Dashboard from './pages/Dashboard';
import Login from './pages/Login';
import Register from './pages/Register';
import PrivateRoute from './components/PrivateRoute';
import API from './api';
import LoginPage from './pages/LoginPage'
import RegisterPage from './pages/RegisterPage'
import GroceryListPage from './pages/GroceryListPage'
import ItemPage from './pages/ItemPage'
import UserPage from './pages/UserPage'

function AppRoutes() {
  const navigate = useNavigate();
  const [dark, setDark] = React.useState(() => localStorage.getItem('theme') === 'dark');

  React.useEffect(() => {
    document.documentElement.classList.toggle('dark', dark);
    localStorage.setItem('theme', dark ? 'dark' : 'light');
  }, [dark]);

  const onLogout = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('display_name');
    localStorage.removeItem('user_id');
    localStorage.removeItem('user_email');
    navigate('/login');
  };

  return (
    <Routes>
      <Route path="/dashboard" element={<PrivateRoute><Dashboard dark={dark} setDark={setDark} onLogout={onLogout} /></PrivateRoute>} />
      <Route path="/login" element={<Login />} />
      <Route path="/register" element={<Register />} />

      <Route path="/grocery-list" element={<PrivateRoute><GroceryListPage /></PrivateRoute>} />

      <Route path="/item" element={<PrivateRoute><ItemPage /></PrivateRoute>} />

      <Route path="/user" element={<PrivateRoute><UserPage /></PrivateRoute>} />
      <Route path="*" element={<Navigate to="/dashboard" replace />} />
      <Route path="/" element={<Navigate to="/dashboard" replace />} />
    </Routes>
  );
}

export default function App() {
  return (<BrowserRouter><AppRoutes /></BrowserRouter>);
}