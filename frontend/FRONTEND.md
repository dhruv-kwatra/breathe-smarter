# Breathe Smarter Frontend Documentation

## Project Structure

```
frontend/
├── src/
│   ├── components/
│   │   ├── SearchBar.js      # Search component
│   │   ├── AQICard.js         # AQI display card
│   │   ├── PredictionChart.js # Chart component
│   │   ├── HealthAdvice.js    # Health recommendations
│   │   └── Map.js             # Interactive map
│   ├── App.js                 # Main app component
│   ├── index.js               # Entry point
│   └── index.css              # Global styles
├── public/
│   └── index.html            # HTML template
└── package.json              # Dependencies
```

## Components

### SearchBar Component
Search functionality to find locations.

**Props:**
- `onSearch` (function): Callback when user searches

**Features:**
- Accepts city names or coordinates
- Debounced search
- Error handling

### AQICard Component
Displays current AQI and weather information.

**Props:**
- `data` (object): AQI data from backend

**Displays:**
- Current AQI value
- Air quality status
- PM2.5, PM10 levels
- Temperature, humidity

### PredictionChart Component
Shows AQI prediction graph.

**Props:**
- `data` (object): Prediction data

**Features:**
- Line chart showing 3-hour forecast
- Trend indicator (worsening/improving)
- Interactive chart.js integration

### HealthAdvice Component
Health recommendations based on AQI.

**Props:**
- `aqi` (number): Current AQI value

**Features:**
- Dynamic advice based on AQI level
- Color-coded status
- AQI scale reference

### Map Component
Interactive map showing location.

**Props:**
- `latitude` (number): Location latitude
- `longitude` (number): Location longitude

**Features:**
- Leaflet-based interactive map
- Marker at searched location
- OpenStreetMap tiles

## Styling

### Tailwind CSS
Primary styling framework with custom configuration.

**Key Utilities:**
- Colors: Blue, green, yellow, red, purple
- Spacing: Consistent padding/margins
- Responsive: Mobile-first design

### Color Scheme
- Primary: Blue (#3b82f6)
- Success: Green (#10b981)
- Warning: Yellow (#f59e0b)
- Danger: Red (#ef4444)
- Info: Purple (#a855f7)

## Installation

```bash
cd frontend
npm install
npm start
```

## Building

```bash
npm run build
```

Output in `build/` directory ready for deployment.

## API Integration

All components use fetch API to communicate with backend:

```javascript
const response = await fetch('http://localhost:8000/endpoint');
const data = await response.json();
```

## Environment Configuration

API base URL can be configured in environment:
- Development: `http://localhost:8000`
- Production: Update in API calls

## Best Practices

1. **State Management:** Use React hooks (useState, useEffect)
2. **Error Handling:** Try-catch blocks for API calls
3. **Loading States:** Show feedback during data fetching
4. **Accessibility:** Semantic HTML and ARIA labels
5. **Performance:** Lazy loading components where possible

## Testing

```bash
npm test
```

Tests run in watch mode with Jest.

## Deployment

### Vercel
```bash
npm run build
vercel --prod
```

### Netlify
```bash
npm run build
netlify deploy --prod --dir=build
```

### GitHub Pages
Update package.json homepage and run:
```bash
npm run build
npm run deploy
```
