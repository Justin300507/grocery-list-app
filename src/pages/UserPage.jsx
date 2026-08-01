import React, { useEffect, useState } from 'react';
import { useNavigate, useParams } from 'react-router-dom';
import API from '../api';

const parseError = (err) => {
    if (!err.response) return null;
    const detail = err.response?.data?.detail;
    if (!detail) return 'Something went wrong. Please try again.';
    if (typeof detail === 'string') return detail;
    if (Array.isArray(detail)) return detail.map(d => d.msg).join(', ');
    return 'Something went wrong. Please try again.';
};

const UserPage = () => {
    const { id } = useParams();
    const [user, setUser] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);
    const navigate = useNavigate();

    useEffect(() => {
        const fetchUser = async () => {
            try {
                const res = await API.get(`/users/${id}`);
                setUser(res.data);
            } catch (err) {
                setError(parseError(err));
            } finally {
                setLoading(false);
            }
        };
        fetchUser();
    }, [id]);

    if (loading) return <div>Loading...</div>;
    if (error) return <div className="text-red-600">{error}</div>;

    return (
        <div className="min-h-screen bg-slate-50 dark:bg-slate-900 flex items-center justify-center p-4 relative overflow-hidden">
            <div className="w-full max-w-md bg-white dark:bg-slate-800 rounded-2xl border border-slate-100 dark:border-slate-700 p-6 shadow-md">
                <h1 className="text-2xl font-bold text-slate-900 dark:text-white">User Profile</h1>
                <div className="mt-4">
                    <p className="text-lg font-medium">Username: {user.username}</p>
                    <p className="text-sm text-slate-500">User ID: {user.id}</p>
                </div>
                <button onClick={() => navigate('/dashboard')} className="mt-6 bg-gradient-to-r from-purple-500 to-pink-500 hover:opacity-90 text-white font-semibold py-2 px-4 rounded-lg shadow-lg">
                    Back to Dashboard
                </button>
            </div>
        </div>
    );
};

export default UserPage;