import React from 'react';
import { useUIStore } from '../context/store';

export default function Navbar() {
  const { darkMode, toggleDarkMode } = useUIStore();

  return (
    <nav className={`${darkMode ? 'bg-gray-800 text-white' : 'bg-white text-gray-900'} shadow-md`}>
      <div className="max-w-7xl mx-auto px-4 py-3 flex justify-between items-center">
        <div className="flex items-center gap-2">
          <div className="w-8 h-8 bg-primary-500 rounded-lg flex items-center justify-center">
            <span className="text-white font-bold">E</span>
          </div>
          <h1 className="text-2xl font-bold">EduMind AI</h1>
        </div>
        
        <div className="flex items-center gap-4">
          <button
            onClick={toggleDarkMode}
            className="p-2 rounded-lg hover:bg-gray-200 dark:hover:bg-gray-700"
          >
            {darkMode ? '☀️' : '🌙'}
          </button>
          
          <div className="w-10 h-10 bg-primary-500 rounded-full flex items-center justify-center text-white font-bold cursor-pointer">
            U
          </div>
        </div>
      </div>
    </nav>
  );
}
