import React from 'react';
import Navbar from '../components/Navbar';
import Sidebar from '../components/Sidebar';

export default function Dashboard() {
  return (
    <div className="flex h-screen">
      <Sidebar />
      <div className="flex-1 flex flex-col">
        <Navbar />
        <main className="flex-1 overflow-auto p-8">
          <div className="max-w-6xl mx-auto">
            <h1 className="text-4xl font-bold mb-8">Dashboard</h1>

            {/* Stats Cards */}
            <div className="grid md:grid-cols-4 gap-4 mb-8">
              {[
                { label: 'Total Materials', value: '12', icon: '📚' },
                { label: 'Quizzes Created', value: '8', icon: '✏️' },
                { label: 'Students', value: '156', icon: '👥' },
                { label: 'Avg Score', value: '78%', icon: '📊' },
              ].map((stat, idx) => (
                <div key={idx} className="card">
                  <div className="text-3xl mb-2">{stat.icon}</div>
                  <p className="text-gray-600 text-sm">{stat.label}</p>
                  <p className="text-2xl font-bold">{stat.value}</p>
                </div>
              ))}
            </div>

            {/* Recent Activity */}
            <div className="grid md:grid-cols-2 gap-8">
              <div className="card">
                <h2 className="text-xl font-bold mb-4">Recent Materials</h2>
                <div className="space-y-4">
                  {[1, 2, 3].map((i) => (
                    <div key={i} className="p-4 bg-gray-50 rounded-lg">
                      <h3 className="font-semibold">Lecture {i}</h3>
                      <p className="text-sm text-gray-600">Today at {10 + i}:00 AM</p>
                    </div>
                  ))}
                </div>
              </div>

              <div className="card">
                <h2 className="text-xl font-bold mb-4">Student Performance</h2>
                <div className="space-y-4">
                  {[
                    { name: 'Chapter 1', avg: '85%' },
                    { name: 'Chapter 2', avg: '78%' },
                    { name: 'Chapter 3', avg: '82%' },
                  ].map((item, i) => (
                    <div key={i} className="flex justify-between items-center">
                      <span>{item.name}</span>
                      <span className="font-bold text-primary-600">{item.avg}</span>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          </div>
        </main>
      </div>
    </div>
  );
}
