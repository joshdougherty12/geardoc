import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import { chosenVehicle, installVehicle, loadVehicle } from './registry';
import { startApp } from './native';
import './styles.css';

const root = document.getElementById('root');
if (!root) throw new Error('index.html is missing #root');

// The app indexes the vehicle's spec as it loads, so the vehicle comes first.
installVehicle(await loadVehicle(chosenVehicle()));
const { App } = await import('./App');

void startApp();

createRoot(root).render(
  <StrictMode>
    <App />
  </StrictMode>,
);
