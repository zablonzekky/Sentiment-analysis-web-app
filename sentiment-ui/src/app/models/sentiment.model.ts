export type Sentiment = 'Positive' | 'Negative' | 'Neutral';

export interface IndividualPostAnalysis {
  id: string;
  platform: string;
  text: string;
  sentiment: Sentiment;
  confidence: number;
  topic_category: string;
  reason: string;
  high_impact_flag: 'Yes' | 'No';
}
