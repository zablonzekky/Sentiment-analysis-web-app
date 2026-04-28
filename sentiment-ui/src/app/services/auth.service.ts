import { Injectable, inject } from '@angular/core';
import { Observable, tap } from 'rxjs';

import { ApiService } from '../core/http/api.service';
import { AuthTokens, LoginRequest } from '../models/auth.model';
import { JwtService } from '../core/auth/jwt.service';

@Injectable({ providedIn: 'root' })
export class AuthService {
  private readonly api = inject(ApiService);
  private readonly jwt = inject(JwtService);

  public login(payload: LoginRequest): Observable<AuthTokens> {
    return this.api.post<LoginRequest, AuthTokens>('/accounts/login/', payload).pipe(
      tap((tokens: AuthTokens) => this.jwt.setToken(tokens.access)),
    );
  }
}
