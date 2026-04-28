import { Routes } from '@angular/router';

export const appRoutes: Routes = [
  { path: '', pathMatch: 'full', redirectTo: 'dashboard' },
  {
    path: 'dashboard',
    loadChildren: () => import('./features/dashboard/dashboard.routes').then((m) => m.dashboardRoutes),
  },
  {
    path: 'analyse',
    loadChildren: () => import('./features/analyse/analyse.routes').then((m) => m.analyseRoutes),
  },
  {
    path: 'post-detail',
    loadChildren: () => import('./features/post-detail/post-detail.routes').then((m) => m.postDetailRoutes),
  },
  {
    path: 'auth',
    loadChildren: () => import('./features/auth/auth.routes').then((m) => m.authRoutes),
  },
];
