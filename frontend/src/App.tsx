import { Suspense, lazy } from 'react';
import { NavLink, Route, Routes } from 'react-router-dom';

import { AppShell } from './components/layout/AppShell';
import { LoadingSpinner } from './components/feedback/LoadingSpinner';

const DashboardPage = lazy(() =>
  import('./pages/DashboardPage').then((module) => ({ default: module.DashboardPage })),
);
const TrainingPage = lazy(() =>
  import('./pages/TrainingPage').then((module) => ({ default: module.TrainingPage })),
);
const PredictionPage = lazy(() =>
  import('./pages/PredictionPage').then((module) => ({ default: module.PredictionPage })),
);

const navigation = [
  { to: '/', label: 'Panel principal' },
  { to: '/entrenamiento', label: 'Entrenamiento y evaluación' },
  { to: '/predicciones', label: 'Predicciones' },
];

function App() {
  return (
    <AppShell
      navigation={
        <>
          {navigation.map((item) => (
            <NavLink
              key={item.to}
              to={item.to}
              end={item.to === '/'}
              className={({ isActive }) =>
                `app-nav__link${isActive ? ' app-nav__link--active' : ''}`
              }
            >
              {item.label}
            </NavLink>
          ))}
        </>
      }
    >
      <Suspense fallback={<LoadingSpinner label="Cargando vista..." />}>
        <Routes>
          <Route path="/" element={<DashboardPage />} />
          <Route path="/entrenamiento" element={<TrainingPage />} />
          <Route path="/predicciones" element={<PredictionPage />} />
        </Routes>
      </Suspense>
    </AppShell>
  );
}

export default App;
