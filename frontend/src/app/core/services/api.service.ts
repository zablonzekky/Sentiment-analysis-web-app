import { inject, Injectable } from '@angular/core';
import { HttpClient, HttpHeaders, HttpParams } from '@angular/common/http';
import { Observable } from 'rxjs';

import { environment } from '../../../environments/environment';

/** Supported request parameters for API calls. */
export interface RequestOptions {
  headers?: HttpHeaders | { [header: string]: string | string[] };
  params?:
    | HttpParams
    | {
        [param: string]:
          | string
          | number
          | boolean
          | ReadonlyArray<string | number | boolean>;
      };
}

/**
 * Base API service for HTTP calls to the Django backend.
 */
@Injectable({ providedIn: 'root' })
export class ApiService {
  private readonly http: HttpClient = inject(HttpClient);
  private readonly apiBaseUrl: string = environment.apiBaseUrl;

  /** Execute GET request against a relative endpoint. */
  public get<TResponse>(endpoint: string, options?: RequestOptions): Observable<TResponse> {
    return this.http.get<TResponse>(this.buildUrl(endpoint), options);
  }

  /** Execute POST request against a relative endpoint. */
  public post<TRequest, TResponse>(
    endpoint: string,
    payload: TRequest,
    options?: RequestOptions,
  ): Observable<TResponse> {
    return this.http.post<TResponse>(this.buildUrl(endpoint), payload, options);
  }

  /** Execute PUT request against a relative endpoint. */
  public put<TRequest, TResponse>(
    endpoint: string,
    payload: TRequest,
    options?: RequestOptions,
  ): Observable<TResponse> {
    return this.http.put<TResponse>(this.buildUrl(endpoint), payload, options);
  }

  /** Execute DELETE request against a relative endpoint. */
  public delete<TResponse>(endpoint: string, options?: RequestOptions): Observable<TResponse> {
    return this.http.delete<TResponse>(this.buildUrl(endpoint), options);
  }

  /** Build a full API URL from a relative endpoint. */
  private buildUrl(endpoint: string): string {
    const normalizedEndpoint: string = endpoint.startsWith('/') ? endpoint : `/${endpoint}`;
    return `${this.apiBaseUrl}${normalizedEndpoint}`;
  }
}
