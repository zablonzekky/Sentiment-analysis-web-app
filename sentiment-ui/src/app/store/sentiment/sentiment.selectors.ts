import { createFeatureSelector, createSelector } from '@ngrx/store';

import { SentimentState } from './sentiment.reducer';

const selectSentimentState = createFeatureSelector<SentimentState>('sentiment');

export const sentimentSelectors = {
  selectLoading: createSelector(selectSentimentState, (state: SentimentState) => state.loading),
  selectResults: createSelector(selectSentimentState, (state: SentimentState) => state.results),
};
