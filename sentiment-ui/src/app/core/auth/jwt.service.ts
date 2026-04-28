import { Injectable } from '@angular/core';

@Injectable({ providedIn: 'root' })
export class JwtService {
  public getToken(): string | null {
    return localStorage.getItem('access_token');
  }
}
