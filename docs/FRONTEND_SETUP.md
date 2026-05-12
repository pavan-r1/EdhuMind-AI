# Frontend Setup Guide

## Prerequisites

- Node.js 14+
- npm or yarn

## Installation

1. **Navigate to Frontend Folder**
```bash
cd frontend
```

2. **Install Dependencies**
```bash
npm install
```

3. **Configure Environment Variables**
```bash
cp .env.example .env
```

Edit `.env` and set:
```
REACT_APP_API_URL=http://localhost:5000/api
```

4. **Start Development Server**
```bash
npm start
```

The application will open at `http://localhost:3000`

## Build for Production

```bash
npm run build
```

This creates an optimized production build in the `build/` folder.

## Project Structure

```
frontend/
├── src/
│   ├── components/      # Reusable components
│   ├── pages/          # Page components
│   ├── services/       # API services
│   ├── context/        # State management (Zustand)
│   ├── styles/         # CSS files
│   ├── App.jsx         # Main app component
│   └── index.js        # Entry point
├── public/             # Static assets
├── package.json        # Dependencies
├── tailwind.config.js  # Tailwind CSS config
└── .env.example        # Environment template
```

## Available Pages

- `/` - Home page
- `/login` - User login
- `/signup` - User registration
- `/dashboard` - Teacher dashboard (protected)
- `/student-dashboard` - Student dashboard (protected)
- `/admin-dashboard` - Admin dashboard (protected)

## Components

- `Navbar` - Top navigation bar
- `Sidebar` - Left navigation sidebar
- Authentication pages (Login, Signup)
- Dashboard layouts

## State Management

Using Zustand for state management:
- `useAuthStore` - Authentication state
- `useMaterialStore` - Materials state
- `useUIStore` - UI state (sidebar, dark mode)

## Styling

- Tailwind CSS for utility-first styling
- Custom CSS in `src/styles/index.css`
- Responsive design with Tailwind breakpoints

## API Integration

All API calls go through `src/services/api.js`:
```javascript
import { authService, materialService } from '../services/api';

// Example usage
const response = await authService.login(email, password);
```

## Deployment

### Vercel (Recommended)

1. Connect GitHub repository to Vercel
2. Set environment variables in Vercel dashboard
3. Deploy automatically on push

### Manual Deployment

1. Build the project: `npm run build`
2. Upload `build/` folder to your hosting service
3. Configure environment variables

## Troubleshooting

**API Connection Error**
- Check if backend is running on port 5000
- Verify REACT_APP_API_URL in .env

**CORS Error**
- Ensure backend has CORS enabled
- Check frontend URL is allowed in backend CORS config

## Next Steps

- Add more dashboard pages
- Implement file upload component
- Add quiz interface
- Build student view pages
- Add dark mode support
