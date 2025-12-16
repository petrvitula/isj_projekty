#!/usr/bin/env python3

class TimeSeriesDB(dict):
    """
    A time series database implementation that stores key-value pairs with timestamps.
    Inherits from dict class and allows storing a list of (timestamp, value) pairs for each key.
    """
    
    def __setitem__(self, key, value):
        """
        Store a new (timestamp, value) pair for the given key.
        Timestamps must form an increasing sequence.
        
        Args:
            key: The key to store the value for
            value: A tuple of (timestamp, actual_value)
        """
        timestamp, actual_value = value
        
        # initialize empty list for new keys
        if key not in self:
            super().__setitem__(key, [])
            
        # get the current time series for the key
        time_series = super().__getitem__(key)
        
        # verify timestamps form an increasing sequence
        if time_series and time_series[-1][0] >= timestamp:
            raise ValueError("Timestamps must form an increasing sequence")
            
        # append the new timestamp-value pair
        time_series.append((timestamp, actual_value))
    
    def __getitem__(self, key):
        """
        Get the value for a key. If key is a tuple (key, timestamp), return the value
        associated with the largest stored timestamp that is <= the given timestamp.
        If key is a string, return the most recent value for that key.
        
        Args:
            key: Either a string key or a tuple (key, timestamp)
            
        Returns:
            The value associated with the key and timestamp
        """
        if isinstance(key, tuple):
            # handle (key, timestamp) lookup
            actual_key, timestamp = key
            time_series = super().__getitem__(actual_key)
            
            # find the most recent value before or at the given timestamp
            latest_value = None
            latest_timestamp = float('-inf')
            
            for stored_timestamp, value in time_series:
                if stored_timestamp <= timestamp and stored_timestamp > latest_timestamp:
                    latest_value = value
                    latest_timestamp = stored_timestamp
                    
            if latest_value is None:
                raise KeyError(f"No valuefound for {actual_key} at or before timestamp {timestamp}")
                
            return latest_value
        else:
            # return the most recent value for the key
            time_series = super().__getitem__(key)
            return time_series[-1][1] if time_series else None


def test():
    time_db = TimeSeriesDB()
    time_db['vibr'] = (1, 'low')
    time_db['vibr'] = (5, 'mid')
    time_db['vibr'] = (8, 'low')
    time_db['vibr'] = (12, 'high')
    time_db['temp'] = (2, 37.6)
    time_db['temp'] = (4, 37.2)
    time_db['temp'] = (17, 37.7)

    assert time_db[('vibr', 1)] == 'low'
    assert time_db[('vibr', 4)] == 'low'
    assert time_db[('vibr', 7)] == 'mid'
    assert time_db['temp'] == 37.7


if __name__ == '__main__':
    test()