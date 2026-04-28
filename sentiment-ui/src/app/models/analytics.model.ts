import { IndividualPostAnalysis } from './sentiment.model';

export interface DistributionRow {
  sentiment: string;
  count: number;
  percentage: number;
}

export interface AnalyticsReport {
  individual_post_analysis: IndividualPostAnalysis[];
  sentiment_distribution: DistributionRow[];
  key_public_themes: Array<Record<string, string | number>>;
  risks: Array<Record<string, string>>;
  opportunities: Array<Record<string, string>>;
  executive_summary: string;
}
