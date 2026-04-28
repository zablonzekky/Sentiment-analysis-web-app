import { Injectable, inject } from '@angular/core';
import { Observable } from 'rxjs';

import { ApiService } from '../core/http/api.service';
import { AnalyticsReport } from '../models/analytics.model';

@Injectable({ providedIn: 'root' })
export class AnalyticsService {
  private readonly api = inject(ApiService);

  public generate(results: Array<Record<string, unknown>>): Observable<AnalyticsReport> {
return this.api.post<{ results: Array<Record<string, unknown>> }, AnalyticsReport>('/analytics/report/', { results });
  }
}
