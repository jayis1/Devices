import React, {useEffect, useState} from 'react';
import {SafeAreaView, Text} from 'react-native';

// Prototype client: set API_URL in a development build; do not embed credentials.
const API_URL = 'http://127.0.0.1:8000';
export default function App() {
  const [status, setStatus] = useState('Loading; prototype only');
  useEffect(() => {
    fetch(`${API_URL}/v1/sites/demo/status`).then(r => r.json()).then(d => setStatus(`${d.state}: ${d.latest?.event ?? 'no observations'}`)).catch(() => setStatus('Offline / unknown'));
  }, []);
  return <SafeAreaView><Text>CivicBoard — demo site</Text><Text>{status}</Text><Text>Human inspection remains authoritative.</Text></SafeAreaView>;
}
