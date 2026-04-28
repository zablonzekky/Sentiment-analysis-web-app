import { Injectable, inject } from '@angular/core';
import { Observable } from 'rxjs';

import { ApiService } from '../core/http/api.service';
import { Post } from '../models/post.model';

@Injectable({ providedIn: 'root' })
export class SentimentService {
  private readonly api = inject(ApiService);

  public analyse(organization: string, posts: Post[]): Observable<Record<string, unknown>> {
return this.api.post<{ organization: string; posts: Post[] }, Record<string, unknown>>('/sentiment/analyse/', { organization, posts });
  }
}
