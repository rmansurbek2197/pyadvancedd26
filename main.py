from datetime import datetime, timedelta
import pandas as pd

class Event:
    def __init__(self, event_time):
        self.event_time = event_time

class Watermark:
    def __init__(self, event_time, delay):
        self.event_time = event_time
        self.delay = delay

    def get_watermark(self):
        return self.event_time + timedelta(seconds=self.delay)

class WatermarkGenerator:
    def __init__(self, delay):
        self.delay = delay
        self.events = []

    def add_event(self, event):
        self.events.append(event)

    def get_watermark(self):
        if not self.events:
            return None
        latest_event_time = max(event.event_time for event in self.events)
        return Watermark(latest_event_time, self.delay).get_watermark()

def main():
    watermark_generator = WatermarkGenerator(10)
    events = [
        Event(datetime(2022, 1, 1, 12, 0, 0)),
        Event(datetime(2022, 1, 1, 12, 1, 0)),
        Event(datetime(2022, 1, 1, 12, 2, 0)),
    ]
    for event in events:
        watermark_generator.add_event(event)
        print(f"Event time: {event.event_time}, Watermark: {watermark_generator.get_watermark()}")

    df = pd.DataFrame({
        'event_time': [event.event_time for event in events],
        'watermark': [watermark_generator.get_watermark() for _ in events]
    })
    print(df)

    watermark_generator = WatermarkGenerator(5)
    events = [
        Event(datetime(2022, 1, 1, 13, 0, 0)),
        Event(datetime(2022, 1, 1, 13, 1, 0)),
        Event(datetime(2022, 1, 1, 13, 2, 0)),
    ]
    for event in events:
        watermark_generator.add_event(event)
        print(f"Event time: {event.event_time}, Watermark: {watermark_generator.get_watermark()}")

    df = pd.DataFrame({
        'event_time': [event.event_time for event in events],
        'watermark': [watermark_generator.get_watermark() for _ in events]
    })
    print(df)

if __name__ == "__main__":
    main()