import React, { useState, useEffect } from 'react';

function HealthAdvice({ aqi }) {
  const [advice, setAdvice] = useState(null);

  useEffect(() => {
    const fetchAdvice = async () => {
      try {
        const response = await fetch(
          `http://localhost:8000/health-advice?aqi=${aqi}`
        );
        const data = await response.json();
        setAdvice(data);
      } catch (error) {
        console.error('Error fetching health advice:', error);
      }
    };

    fetchAdvice();
  }, [aqi]);

  const getAdviceStyle = (status) => {
    switch (status) {
      case 'Good':
        return 'border-l-4 border-green-500 bg-green-50';
      case 'Moderate':
        return 'border-l-4 border-yellow-500 bg-yellow-50';
      case 'Unhealthy for Sensitive Groups':
        return 'border-l-4 border-orange-500 bg-orange-50';
      case 'Unhealthy':
        return 'border-l-4 border-red-500 bg-red-50';
      default:
        return 'border-l-4 border-purple-500 bg-purple-50';
    }
  };

  if (!advice) {
    return <div className="text-center text-gray-500">Loading advice...</div>;
  }

  return (
    <div className="bg-white rounded-lg shadow-lg p-8">
      <h3 className="text-2xl font-bold mb-4 text-gray-800">💡 Health Recommendations</h3>
      
      <div className={`${getAdviceStyle(advice.status)} p-6 rounded-lg mb-4`}>
        <p className="text-lg font-semibold text-gray-800 mb-3">
          Status: <span className="text-blue-600">{advice.status}</span>
        </p>
        <p className="text-gray-700 leading-relaxed">{advice.advice}</p>
      </div>

      <div className="mt-6 bg-gray-50 p-4 rounded-lg">
        <h4 className="font-bold text-gray-800 mb-3">📋 AQI Scale:</h4>
        <div className="space-y-2 text-sm">
          <p><span className="font-semibold text-green-600">0-50:</span> Good - Safe for all activities</p>
          <p><span className="font-semibold text-yellow-600">50-100:</span> Moderate - Sensitive groups may be affected</p>
          <p><span className="font-semibold text-orange-600">100-150:</span> Unhealthy for Sensitive Groups - Reduce outdoor activity</p>
          <p><span className="font-semibold text-red-600">150-200:</span> Unhealthy - Wear mask if outdoors</p>
          <p><span className="font-semibold text-purple-600">200+:</span> Very Unhealthy/Hazardous - Avoid outdoor exposure</p>
        </div>
      </div>
    </div>
  );
}

export default HealthAdvice;
