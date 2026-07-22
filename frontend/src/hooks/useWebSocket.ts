// src/hooks/useWebSocket.ts
//
// Generic reconnecting WebSocket hook.
// Usage:
//   const { isConnected, lastMessage } = useWebSocket(`${config.wsUrl}/events`);

import { useState, useEffect, useRef } from 'react';

interface WebSocketMessage<T = unknown> {
  type: string;
  data: T;
}

export function useWebSocket<T = unknown>(url: string) {
  const [isConnected, setIsConnected] = useState(false);
  const [lastMessage, setLastMessage] = useState<WebSocketMessage<T> | null>(null);
  const wsRef = useRef<WebSocket | null>(null);

  useEffect(() => {
    let reconnectTimeout: ReturnType<typeof setTimeout>;

    const connect = () => {
      const ws = new WebSocket(url);

      ws.onopen = () => {
        setIsConnected(true);
        console.log('[WS] Connected');
      };

      ws.onmessage = (event) => {
        try {
          setLastMessage(JSON.parse(event.data) as WebSocketMessage<T>);
        } catch {
          console.error('[WS] Failed to parse message:', event.data);
        }
      };

      ws.onclose = () => {
        setIsConnected(false);
        console.log('[WS] Disconnected — reconnecting in 3 s…');
        reconnectTimeout = setTimeout(connect, 3000);
      };

      ws.onerror = (err) => console.error('[WS] Error:', err);

      wsRef.current = ws;
    };

    connect();

    return () => {
      clearTimeout(reconnectTimeout);
      wsRef.current?.close();
    };
  }, [url]);

  return { isConnected, lastMessage };
}
