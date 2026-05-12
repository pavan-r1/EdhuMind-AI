import React from 'react';

export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-primary-500 to-primary-700 text-white">
      {/* Navigation */}
      <nav className="max-w-7xl mx-auto px-4 py-6 flex justify-between items-center">
        <div className="flex items-center gap-2">
          <div className="w-10 h-10 bg-white rounded-lg flex items-center justify-center">
            <span className="text-primary-600 font-bold text-lg">E</span>
          </div>
          <h1 className="text-2xl font-bold">EduMind AI</h1>
        </div>
        <div className="flex gap-4">
          <a href="/login" className="px-6 py-2 bg-white text-primary-600 rounded-lg font-semibold hover:bg-gray-100 transition">
            Login
          </a>
          <a href="/signup" className="px-6 py-2 bg-primary-600 text-white rounded-lg font-semibold hover:bg-primary-700 transition">
            Sign Up
          </a>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="max-w-7xl mx-auto px-4 py-20 text-center">
        <h2 className="text-5xl font-bold mb-6">AI-Powered Education Platform</h2>
        <p className="text-xl mb-8 opacity-90">
          Transform your classroom with AI-generated summaries, quizzes, and intelligent tutoring
        </p>
        <a
          href="/signup"
          className="inline-block px-8 py-4 bg-white text-primary-600 rounded-lg font-bold text-lg hover:bg-gray-100 transition"
        >
          Get Started Free
        </a>
      </section>

      {/* Features */}
      <section className="bg-gray-50 text-gray-900 py-20">
        <div className="max-w-7xl mx-auto px-4">
          <h3 className="text-3xl font-bold text-center mb-16">Key Features</h3>
          <div className="grid md:grid-cols-3 gap-8">
            {[
              {
                title: 'Smart Summaries',
                description: 'AI-generated summaries from your study materials',
                icon: '📝',
              },
              {
                title: 'Auto Quiz Generator',
                description: 'Create quizzes automatically from notes',
                icon: '✏️',
              },
              {
                title: 'AI Chatbot',
                description: 'Ask doubts and get instant answers',
                icon: '🤖',
              },
              {
                title: 'Analytics Dashboard',
                description: 'Track student performance in real-time',
                icon: '📊',
              },
              {
                title: 'Easy File Upload',
                description: 'Upload PDFs, PPTs, and DOCX files',
                icon: '📚',
              },
              {
                title: 'Multi-user Support',
                description: 'For teachers, students, and admins',
                icon: '👥',
              },
            ].map((feature, idx) => (
              <div key={idx} className="card text-center">
                <div className="text-4xl mb-4">{feature.icon}</div>
                <h4 className="text-xl font-bold mb-2">{feature.title}</h4>
                <p className="text-gray-600">{feature.description}</p>
              </div>
            ))}
          </div>
        </div>
      </section>
    </div>
  );
}
