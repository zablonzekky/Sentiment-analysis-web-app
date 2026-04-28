import { createReducer, on } from '@ngrx/store';

import { IndividualPostAnalysis } from '../../models/sentiment.model';
import { sentimentActions } from './sentiment.actions';

export interface SentimentState {
  loading: boolean;
  results: IndividualPostAnalysis[];
  error?: string;
}

export const initialSentimentState: SentimentState = {
  loading: false,
  results: [],
};

export const sentimentReducer = createReducer(
  initialSentimentState,
  on(sentimentActions.loadStarted, (state) => ({ ...state, loading: true, error: undefined })),
  on(sentimentActions.loadSucceeded, (state, { results }) => ({ ...state, loading: false, results })),
  on(sentimentActions.loadFailed, (state, { error }) => ({ ...state, loading: false, error })),
);
