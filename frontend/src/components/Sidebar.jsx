import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import { useUIStore } from '../context/store';

const menuItems = [
  { label: 'Dashboard', path: '/dashboard', icon: '📊' },
  { label: 'Materials', path: '/materials', icon: '📚' },
  { label: 'Quizzes', path: '/quizzes', icon: '✏️' },
  { label: 'Assignments', path: '/assignments', icon: '📝' },
  { label: 'Analytics', path: '/analytics', icon: '📈' },
  { label: 'Settings', path: '/settings', icon: '⚙️' },
];

export default function Sidebar() {
  const { sidebarOpen, toggleSidebar } = useUIStore();
  const location = useLocation();

  return (
    <aside className={`${sidebarOpen ? 'w-64' : 'w-20'} bg-gray-900 text-white transition-all duration-300 min-h-screen`}>
      <div className="p-4 flex justify-between items-center">
        {sidebarOpen && <h2 className="font-bold">Menu</h2>}
        <button onClick={toggleSidebar} className="p-2 hover:bg-gray-800 rounded">
          {sidebarOpen ? '←' : '→'}
        </button>
      </div>

      <nav className="mt-8">
        {menuItems.map((item) => (
          <Link
            key={item.path}
            to={item.path}
            className={`flex items-center gap-4 px-4 py-3 transition-colors ${
              location.pathname === item.path
                ? 'bg-primary-500 border-l-4 border-primary-700'
                : 'hover:bg-gray-800'
            }`}
          >
            <span className="text-xl">{item.icon}</span>
            {sidebarOpen && <span>{item.label}</span>}
          </Link>
        ))}
      </nav>
    </aside>
  );
}
