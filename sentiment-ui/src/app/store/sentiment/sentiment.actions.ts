import { createActionGroup, emptyProps, props } from '@ngrx/store';

import { IndividualPostAnalysis } from '../../models/sentiment.model';

export const sentimentActions = createActionGroup({
  source: 'Sentiment',
  events: {
    'Load Started': emptyProps(),
    'Load Succeeded': props<{ results: IndividualPostAnalysis[] }>(),
    'Load Failed': props<{ error: string }>(),
  },
});
