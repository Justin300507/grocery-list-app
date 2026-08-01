import React, { useEffect, useState } from 'react';
import API from '../api';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import { Plus, Users } from 'lucide-react';

const Dashboard = ({ dark, setDark, onLogout }) => {
  const [stats, setStats] = useState({});
  const [loading, setLoading] = useState(true);
  const [slowLoad, setSlowLoad] = useState(false);

  useEffect(() => {
    const fetchStats = async () => {
      for (let attempt = 1; attempt <= 3; attempt++) {
        try {
          const res = await API.get('/stats/summary');
          setStats(res.data);
          setLoading(false);
          return;
        } catch (err) {
          setSlowLoad(true);
          if (attempt < 3) {
            await new Promise(r => setTimeout(r, 15000));
          }
        }
      }
      setLoading(false);
    };
    fetchStats();
  }, []);

  return (
    <div className="animate-fade-in-up">
      <header className="flex justify-between items-center mb-6">
        <h1 className="text-2xl font-bold text-slate-900 dark:text-white">Dashboard</h1>
        <button className="flex items-center gap-2 bg-gradient-to-r from-purple-500 to-pink-500 text-white rounded-lg px-4 py-2">
          <Plus size={16} /> Add Item
        </button>
      </header>
      {loading ? (
        <div className="space-y-3">
          {[...Array(4)].map((_, i) => (
            <div key={i} className="skeleton h-16" />
          ))}
        </div>
      ) : (
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 auto-rows-[minmax(140px,auto)]">
          <div className="bg-white dark:bg-slate-800 rounded-2xl border border-slate-100 dark:border-slate-700 p-5 shadow-[0_2px_8px_rgba(0,0,0,0.04)] hover:shadow-[0_8px_24px_rgba(0,0,0,0.08)] hover:scale-[1.02] transition-all duration-200">
            <h3 className="font-semibold text-slate-900 dark:text-white mb-4">Total Users</h3>
            <p className="text-2xl font-bold tracking-tight text-slate-900 dark:text-white">{stats.totalUsers || 0}</p>
          </div>
          <div className="bg-white dark:bg-slate-800 rounded-2xl border border-slate-100 dark:border-slate-700 p-5 shadow-[0_2px_8px_rgba(0,0,0,0.04)] hover:shadow-[0_8px_24px_rgba(0,0,0,0.08)] hover:scale-[1.02] transition-all duration-200">
            <h3 className="font-semibold text-slate-900 dark:text-white mb-4">Total Grocery Lists</h3>
            <p className="text-2xl font-bold tracking-tight text-slate-900 dark:text-white">{stats.totalGroceryLists || 0}</p>
          </div>
          <div className="bg-white dark:bg-slate-800 rounded-2xl border border-slate-100 dark:border-slate-700 p-5 shadow-[0_2px_8px_rgba(0,0,0,0.04)] hover:shadow-[0_8px_24px_rgba(0,0,0,0.08)] hover:scale-[1.02] transition-all duration-200">
            <h3 className="font-semibold text-slate-900 dark:text-white mb-4">Total Items</h3>
            <p className="text-2xl font-bold tracking-tight text-slate-900 dark:text-white">{stats.totalItems || 0}</p>
          </div>
          <div className="bg-white dark:bg-slate-800 rounded-2xl border border-slate-100 dark:border-slate-700 p-5 shadow-[0_2px_8px_rgba(0,0,0,0.04)] hover:shadow-[0_8px_24px_rgba(0,0,0,0.08)] hover:scale-[1.02] transition-all duration-200">
            <h3 className="font-semibold text-slate-900 dark:text-white mb-4">Active Grocery Lists</h3>
            <p className="text-2xl font-bold tracking-tight text-slate-900 dark:text-white">{stats.activeGroceryLists || 0}</p>
          </div>
        </div>
      )}
      <div className="bg-white dark:bg-slate-800 rounded-2xl border border-slate-100 dark:border-slate-700 p-5 mt-6">
        <h3 className="font-semibold text-slate-900 dark:text-white mb-4">Monthly Overview</h3>
        <ResponsiveContainer width="100%" height={240}>
          <BarChart data={stats.monthlyData || []}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="month" />
            <YAxis />
            <Tooltip />
            <Bar dataKey="total" fill="#6366f1" />
          </BarChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
};

export default Dashboard;