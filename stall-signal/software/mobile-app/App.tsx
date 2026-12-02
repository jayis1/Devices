import React from 'react';
import {SafeAreaView, Text} from 'react-native';

// UI contract stub only. Public screen consumes aggregate GET /api/v1/status.
export default function App() {
  return <SafeAreaView><Text>StallSignal — availability is an estimate. Verify in person.</Text></SafeAreaView>;
}
