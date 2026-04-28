export interface Post {
  id: string;
  platform: 'Reddit' | 'Facebook' | 'Twitter' | 'Other';
  text: string;
  metadata?: {
    timestamp?: string;
    engagement_score?: number;
  };
}
