import React from 'react';
import { Line } from 'react-chartjs-2';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js';

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend
);

function PredictionChart({ data }) {
  const chartData = {
    labels: ['Current', '1 Hour', '2 Hours', '3 Hours'],
    datasets: [
      {
        label: 'AQI Prediction',
        data: [
          data.current_aqi,
          data.predicted_aqi_1h,
          data.predicted_aqi_2h,
          data.predicted_aqi_3h,
        ],
        borderColor: '#3b82f6',
        backgroundColor: 'rgba(59, 130, 246, 0.1)',
        borderWidth: 3,
        fill: true,
        tension: 0.4,
        pointRadius: 6,
        pointBackgroundColor: '#3b82f6',
        pointBorderColor: '#fff',
        pointBorderWidth: 2,
      },
    ],
  };

  const options = {
    responsive: true,
    plugins: {
      legend: {
        position: 'top',
        labels: {
          font: {
            size: 14,
            weight: 'bold',
          },
        },
      },
      title: {
        display: true,
        text: 'AQI Prediction (Next 3 Hours)',
        font: {
          size: 18,
          weight: 'bold',
        },
      },
    },
    scales: {
      y: {
        beginAtZero: true,
        title: {
          display: true,
          text: 'AQI Value',
          font: {
            size: 14,
            weight: 'bold',
          },
        },
      },
    },
  };

  return (
    <div className="bg-white rounded-lg shadow-lg p-8 mb-6">
      <div className="bg-blue-50 border-l-4 border-blue-500 p-4 mb-6 rounded">
        <p className="text-gray-700 font-semibold">
          <span className="text-blue-600">Trend:</span> {data.trend.toUpperCase()}
        </p>
      </div>
      <Line data={chartData} options={options} />
    </div>
  );
}

export default PredictionChart;
