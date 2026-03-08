import React from 'react';
import './App.css';

function App() {
  return (
    <div style={{ minHeight: '100vh', display: 'flex', flexDirection: 'column' }}>
      <header style={{ background: 'linear-gradient(to right, #2563eb, #059669)', color: 'white', padding: '24px', boxShadow: '0 10px 15px rgba(0,0,0,0.1)' }}>
        <h1 style={{ fontSize: '32px', fontWeight: 'bold', marginBottom: '8px', margin: '0' }}>🌱 Breathe Smarter</h1>
        <p style={{ opacity: 0.9, margin: '0' }}>Hyperlocal Air Quality Insights with AI</p>
      </header>

      <main style={{ flex: 1, padding: '32px', textAlign: 'center', background: 'linear-gradient(135deg, #eff6ff 0%, #f0fdf4 100%)' }}>
        <h2 style={{ fontSize: '28px', fontWeight: 'bold', marginBottom: '24px', color: '#1f2937' }}>
          ✅ Platform Status
        </h2>
        
        <div style={{ maxWidth: '700px', margin: '0 auto', background: 'white', padding: '32px', borderRadius: '12px', boxShadow: '0 4px 6px rgba(0,0,0,0.1)' }}>
          <p style={{ fontSize: '18px', marginBottom: '24px', color: '#059669', fontWeight: 'bold' }}>✅ Backend is running!</p>
          
          <div style={{ textAlign: 'left', marginBottom: '24px' }}>
            <h3 style={{ fontWeight: 'bold', marginBottom: '12px', fontSize: '18px', color: '#1f2937' }}>🔗 Quick Links:</h3>
            <ul style={{ listStyle: 'none', padding: 0, margin: 0 }}>
              <li style={{ marginBottom: '12px' }}>
                <a href="http://localhost:3000" style={{ color: '#2563eb', textDecoration: 'none', fontSize: '16px', fontWeight: '500' }}>
                  📊 Frontend: Running on http://localhost:3000
                </a>
              </li>
              <li style={{ marginBottom: '12px' }}>
                <a href="http://localhost:8000" style={{ color: '#2563eb', textDecoration: 'none', fontSize: '16px', fontWeight: '500' }}>
                  🔌 Backend: http://localhost:8000
                </a>
              </li>
              <li style={{ marginBottom: '12px' }}>
                <a href="http://localhost:8000/docs" style={{ color: '#2563eb', textDecoration: 'none', fontSize: '16px', fontWeight: '500' }}>
                  📖 API Documentation: http://localhost:8000/docs
                </a>
              </li>
              <li style={{ marginBottom: '12px' }}>
                <a href="http://localhost:8000/health" style={{ color: '#059669', textDecoration: 'none', fontSize: '16px', fontWeight: '500' }}>
                  ✓ Health Check: http://localhost:8000/health
                </a>
              </li>
            </ul>
          </div>

          <div style={{ padding: '16px', background: '#f0fdf4', borderRadius: '8px', marginBottom: '16px', textAlign: 'left' }}>
            <h3 style={{ fontWeight: 'bold', marginBottom: '8px', color: '#059669', fontSize: '16px', margin: '0 0 12px 0' }}>✨ Features Available:</h3>
            <ul style={{ listStyle: 'none', padding: '0', margin: '0', fontSize: '14px', color: '#365f0f' }}>
              <li style={{ marginBottom: '6px' }}>✓ Real-time AQI dashboard</li>
              <li style={{ marginBottom: '6px' }}>✓ AI-powered predictions (1-3 hours)</li>
              <li style={{ marginBottom: '6px' }}>✓ Health recommendations</li>
              <li style={{ marginBottom: '6px' }}>✓ Interactive maps</li>
              <li>✓ Location search functionality</li>
            </ul>
          </div>
        </div>
      </main>

      <footer style={{ background: '#1f2937', color: 'white', textAlign: 'center', padding: '24px' }}>
        <p style={{ margin: '0' }}>© 2024 Breathe Smarter - AI-Powered Air Quality Platform</p>
      </footer>
    </div>
  );
}

export default App;
