import { inject } from '@angular/core';
import { CanActivateFn, Router } from '@angular/router';

import { JwtService } from './jwt.service';

export const authGuard: CanActivateFn = () => {
  const jwtService = inject(JwtService);
  const router = inject(Router);
  if (jwtService.getToken()) {
    return true;
  }
  return router.parseUrl('/auth/login');
};
