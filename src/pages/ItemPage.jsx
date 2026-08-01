import React, { useEffect, useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import API from '../api';

const ItemPage = () => {
  const { id } = useParams();
  const navigate = useNavigate();
  const [item, setItem] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchItem = async () => {
      try {
        const response = await API.get(`/items/${id}`);
        setItem(response.data);
      } catch (err) {
        setError('Failed to fetch item.');
      } finally {
        setLoading(false);
      }
    };
    fetchItem();
  }, [id]);

  const handleDelete = async () => {
    if (window.confirm('Are you sure you want to delete this item?')) {
      try {
        await API.delete(`/items/${id}`);
        navigate('/dashboard');
      } catch (err) {
        setError('Failed to delete item.');
      }
    }
  };

  if (loading) return <div>Loading...</div>;
  if (error) return <div className="text-red-600">{error}</div>;

  return (
    <div className="min-h-screen bg-slate-50 dark:bg-slate-900 flex items-center justify-center p-4 relative overflow-hidden">
      <div className="w-full max-w-md bg-white dark:bg-slate-800 rounded-2xl border border-slate-100 dark:border-slate-700 p-6 shadow-md">
        <h1 className="text-2xl font-bold text-slate-900 dark:text-white mb-4">Item Details</h1>
        <p className="text-lg font-medium text-slate-700 dark:text-slate-300">Name: {item.name}</p>
        <p className="text-lg font-medium text-slate-700 dark:text-slate-300">Quantity: {item.quantity}</p>
        <p className="text-lg font-medium text-slate-700 dark:text-slate-300">Grocery List ID: {item.grocery_list_id}</p>
        <button onClick={handleDelete} className="mt-4 bg-red-600 text-white py-2 px-4 rounded hover:bg-red-700 transition duration-200">Delete Item</button>
      </div>
    </div>
  );
};

export default ItemPage;