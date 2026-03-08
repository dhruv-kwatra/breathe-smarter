import React from 'react';

function AQICard({ data }) {
  const getAQIColor = (aqi) => {
    if (aqi <= 50) return 'bg-green-500';
    if (aqi <= 100) return 'bg-yellow-500';
    if (aqi <= 150) return 'bg-orange-500';
    if (aqi <= 200) return 'bg-red-500';
    if (aqi <= 300) return 'bg-purple-600';
    return 'bg-maroon-800';
  };

  const getStatusColor = (status) => {
    switch (status) {
      case 'Good':
        return 'text-green-600';
      case 'Moderate':
        return 'text-yellow-600';
      case 'Unhealthy for Sensitive Groups':
        return 'text-orange-600';
      case 'Unhealthy':
        return 'text-red-600';
      default:
        return 'text-purple-600';
    }
  };

  return (
    <div className="bg-white rounded-lg shadow-lg p-8 mb-6">
      <h2 className="text-2xl font-bold mb-6 text-gray-800">{data.city}</h2>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className={`${getAQIColor(data.aqi)} rounded-lg p-8 text-white text-center`}>
          <p className="text-lg font-semibold mb-2">Current AQI</p>
          <p className="text-5xl font-bold mb-2">{Math.round(data.aqi)}</p>
          <p className={`text-lg font-semibold ${getStatusColor(data.status)}`}>
            {data.status}
          </p>
        </div>

        <div className="space-y-4">
          {data.pm25 && (
            <div className="flex justify-between items-center border-b pb-2">
              <span className="text-gray-600 font-semibold">PM2.5:</span>
              <span className="text-lg font-bold text-gray-800">{data.pm25.toFixed(1)} µg/m³</span>
            </div>
          )}
          {data.pm10 && (
            <div className="flex justify-between items-center border-b pb-2">
              <span className="text-gray-600 font-semibold">PM10:</span>
              <span className="text-lg font-bold text-gray-800">{data.pm10.toFixed(1)} µg/m³</span>
            </div>
          )}
          {data.temperature && (
            <div className="flex justify-between items-center border-b pb-2">
              <span className="text-gray-600 font-semibold">Temperature:</span>
              <span className="text-lg font-bold text-gray-800">{data.temperature}°C</span>
            </div>
          )}
          {data.humidity && (
            <div className="flex justify-between items-center">
              <span className="text-gray-600 font-semibold">Humidity:</span>
              <span className="text-lg font-bold text-gray-800">{data.humidity}%</span>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default AQICard;
