import { inject, Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

import { environment } from '../../../environments/environment';

@Injectable({ providedIn: 'root' })
export class ApiService {
  private readonly http = inject(HttpClient);

  public get<TResponse>(endpoint: string): Observable<TResponse> {
    return this.http.get<TResponse>(`${environment.apiBaseUrl}${endpoint}`);
  }

  public post<TRequest, TResponse>(endpoint: string, payload: TRequest): Observable<TResponse> {
    return this.http.post<TResponse>(`${environment.apiBaseUrl}${endpoint}`, payload);
  }
}
