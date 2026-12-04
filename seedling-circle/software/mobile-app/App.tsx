import React, {useEffect, useState} from 'react';
import {SafeAreaView, Text, View} from 'react-native';
type Event = {node_id:string; kind:string; observed_at:string; stale:boolean; weight_g?:number; action?:string; temp_c?:number; rh_pct?:number};
export default function App() {
 const [events,setEvents]=useState<Event[]>([]);
 useEffect(()=>{fetch('http://127.0.0.1:8000/events').then(r=>r.json()).then(setEvents).catch(()=>setEvents([]));},[]);
 return <SafeAreaView style={{padding:24}}><Text style={{fontSize:24,fontWeight:'700'}}>SeedlingCircle</Text><Text>Local prototype · volunteer-confirmed stock context</Text>{events.length===0?<Text>No gateway events loaded. Connect to the site API.</Text>:events.map((e,i)=><View key={`${e.node_id}-${i}`} style={{paddingVertical:12}}><Text>{e.node_id} · {e.kind} {e.stale?'· STALE':''}</Text><Text>{e.weight_g !== undefined ? `${e.weight_g} g relative tray reading` : e.action ?? `${e.temp_c ?? '—'} °C · ${e.rh_pct ?? '—'}% RH`}</Text></View>)}</SafeAreaView>;
}
