import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import API from '../api';

const GroceryListPage = () => {
  const [groceryLists, setGroceryLists] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const navigate = useNavigate();

  const fetchGroceryLists = async () => {
    try {
      const response = await API.get('/grocery-lists');
      setGroceryLists(response.data);
    } catch (err) {
      setError('Failed to fetch grocery lists.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchGroceryLists();
  }, []);

  const handleCreateList = async (title) => {
    try {
      const response = await API.post('/grocery-lists', { title });
      setGroceryLists((prev) => [...prev, response.data]);
    } catch (err) {
      setError('Failed to create grocery list.');
    }
  };

  if (loading) return <div>Loading...</div>;
  if (error) return <div className="text-red-600">{error}</div>;

  return (
    <div className="min-h-screen bg-slate-50 dark:bg-slate-900 flex flex-col p-4">
      <h1 className="text-2xl font-bold text-slate-900 dark:text-white mb-4">Grocery Lists</h1>
      <button
        onClick={() => handleCreateList('New Grocery List')}
        className="bg-gradient-to-r from-purple-500 to-pink-500 text-white px-4 py-2 rounded-lg shadow-lg hover:opacity-90"
      >
        Create Grocery List
      </button>
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4 mt-4">
        {groceryLists.map((list) => (
          <div key={list.id} className="bg-white dark:bg-slate-800 rounded-2xl border border-slate-100 dark:border-slate-700 p-5 shadow-[0_2px_8px_rgba(0,0,0,0.04)] hover:shadow-[0_8px_24px_rgba(0,0,0,0.08)] hover:scale-[1.02] transition-all duration-200">
            <h2 className="text-lg font-semibold text-slate-900 dark:text-white">{list.title}</h2>
            <button
              onClick={() => navigate(`/grocery-lists/${list.id}`)}
              className="mt-2 bg-purple-600 text-white px-3 py-1 rounded-lg"
            >
              View
            </button>
          </div>
        ))}
      </div>
    </div>
  );
};

export default GroceryListPage;