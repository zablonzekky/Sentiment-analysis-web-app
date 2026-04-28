/** Allowed sentiment labels. */
export type SentimentLabel = 'Positive' | 'Negative' | 'Neutral';

/** Allowed topic categories from the analytics taxonomy. */
export type TopicCategory =
  | 'Brand Reputation'
  | 'Customer Service'
  | 'Pricing & Value'
  | 'Network / Product Quality'
  | 'Policy & Regulation'
  | 'Security & Privacy'
  | 'Misinformation'
  | 'General Discussion';

/** Urgency levels for PR risk output. */
export type UrgencyLevel = 'Critical' | 'High' | 'Medium' | 'Low';

/** Input post shape from ingestion. */
export interface IngestedPost {
  id: string;
  platform: 'Reddit' | 'Facebook' | 'Twitter' | 'Other';
  text: string;
  metadata?: {
    timestamp?: string;
    engagement_score?: number;
  };
}

/** Section 1: Individual Post Analysis entry. */
export interface IndividualPostAnalysis {
  id: string;
  platform: IngestedPost['platform'];
  text: string;
  sentiment: SentimentLabel;
  confidence: number;
  topicCategory: TopicCategory;
  reason: string;
  highImpactFlag: 'Yes' | 'No';
  highImpactExplanation?: string;
  uncertaintyNote?: string;
}

/** Section 2: Sentiment distribution row. */
export interface SentimentDistributionRow {
  sentiment: SentimentLabel | 'Total';
  count: number;
  percentage: number;
}

/** Section 3: Key public theme summary entry. */
export interface KeyPublicTheme {
  theme: string;
  frequency: number;
  sentimentLean: SentimentLabel | 'Mixed';
  description: string;
}

/** Section 4: Risk assessment entry. */
export interface PrRisk {
  description: string;
  urgency: UrgencyLevel;
  recommendedAction: string;
}

/** Section 4: Opportunity assessment entry. */
export interface PrOpportunity {
  description: string;
  suggestedEngagementTactic: string;
}

/** Section 5: Executive summary object. */
export interface ExecutiveSummary {
  overview: string;
  pressingConcern: string;
  notablePositiveSignal: string;
  immediateAction: string;
}

/** Complete analytics payload matching sections 1-5. */
export interface SentimentAnalysisReport {
  organization: string;
  context?: string;
  individualPostAnalysis: IndividualPostAnalysis[];
  sentimentDistribution: SentimentDistributionRow[];
  keyPublicThemes: KeyPublicTheme[];
  risks: PrRisk[];
  opportunities: PrOpportunity[];
  executiveSummary: ExecutiveSummary;
}
