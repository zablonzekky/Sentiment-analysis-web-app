import { Injectable, inject } from '@angular/core';
import { Observable } from 'rxjs';

import { ApiService } from '../core/http/api.service';
import { Post } from '../models/post.model';

@Injectable({ providedIn: 'root' })
export class IngestionService {
  private readonly api = inject(ApiService);

  public collect(query: string, platforms: Array<'Reddit' | 'Facebook'>, limit = 20): Observable<{ posts: Post[] }> {
return this.api.post<{ query: string; platforms: Array<'Reddit' | 'Facebook'>; limit: number }, { posts: Post[] }>('/ingestion/collect/', { query, platforms, limit });
  }
}
