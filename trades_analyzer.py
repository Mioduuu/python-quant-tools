trades = [
    {"pair": "EURUSD", "pnl": 250, "duration_min": 45},
    {"pair": "GBPUSD", "pnl": -30, "duration_min": 120},
    {"pair": "EURUSD", "pnl": 100, "duration_min": 30},
    {"pair": "USDJPY", "pnl": -50, "duration_min": 200},
    {"pair": "EURUSD", "pnl": -70, "duration_min": 15},
    {"pair": "GBPUSD", "pnl": 90, "duration_min": 80},
    {"pair": "EURUSD", "pnl": 100, "duration_min": 60},
    {"pair": "USDJPY", "pnl": -20, "duration_min": 300},
    {"pair": "GBPUSD", "pnl": 150, "duration_min": 45},
    {"pair": "EURUSD", "pnl": -40, "duration_min": 90},
]

def count_pnl(lists):

    pnl = 0
    
    for result, value in lists:
        pnl += value
    
    return pnl

def count_winrate(lists):

    win_rate = 0
    wins = 0
    losses = 0
    total = 0

    for result, value in lists:
        
        if result == "win":
            wins += 1
        
        else:
            losses += 1
    
    total = wins + losses
    win_rate = wins/total
    
    return win_rate

def total_pnl(results):
    
    total = 0

    for trade in results:
        total += trade['pnl']
    
    return total

def count_trades(results):
    return len(results)

def win_count(results):

    win_counter = 0

    for trade in results:
        if trade["pnl"] > 0:
            win_counter += 1
    
    return win_counter

def max_drawdown(results):
    
    equity = 0
    peak = 0
    max_dd = 0

    for trade in results:
        
        value = trade["pnl"]

        equity += value

        if equity > peak:
            peak = equity
        
        drawdown = peak - equity

        if drawdown > max_dd:
            max_dd = drawdown

    return max_dd

def winning_trades(results):

    result = []

    for trade in results:
        if trade['pnl'] > 0:
            result.append(trade)
    return result

def losing_trades(results):

    result = []

    for trade in results:
        if trade['pnl'] < 0:
            result.append(trade)
    return result

def trades_for_pair(results, symbol):

    summary = []

    for trade in results:
        if trade['pair'] == symbol:
            summary.append(trade)
    return summary

def pnl_per_pair(results):

    result = {}

    for trade in results:
        key = trade["pair"]
        if key not in result:
            result[key] = 0
        result[key] += trade["pnl"]
    return result

def trade_count_per_pair(results):

    result = {}

    for trade in results:
        
        key = trade["pair"]
        
        if key not in result:
            result[key] = 0
        
        result[key] += 1
              
    return result        

def best_trade(results):

    best_result = {}
    max_pnl = float('-inf')

    for trade in results:
        value = trade["pnl"]
        
        if value > max_pnl:
            max_pnl = value
            best_result = trade

    return best_result

def average_duration(results):

    avg_duration = 0
    counter = 0

    for trade in results:
        counter += 1
        avg_duration +=trade["duration_min"]

    avg_duration_final = avg_duration / counter
    # wiem ze moglbym zamiast counter tez dac avg_duration / len(trades)
    return avg_duration_final

def top_3_trades(results):

    sorted_trades = sorted(results, key=lambda t: t["pnl"], reverse=True)

    return sorted_trades[:3]

#print(top_3_trades(trades))

def worst_trade_for_pair(results, pair):

    collection = []    

    for trade in results:

        if trade["pair"] == pair:
            collection.append(trade)
    if not collection:
        return None

    worst_trade = sorted(collection, key=lambda t: t["pnl"])
    return worst_trade[0]

def stats_for_pair(trades, pair):

    counter_data = trades_for_pair(trades, pair)

    if not counter_data:
        return{
            'count':0,
            'total_pnl':0,
            'win_rate':0,
            'avg_duration':0
        }

    return{
        'count': len(counter_data),
        'total_pnl': total_pnl(counter_data),
        'win_rate': win_count(counter_data) / len(counter_data),
        'avg_duration': average_duration(counter_data)
    }

def print_report(trades):
    print(40 * "=")
    print(9*" " + "TRADING HISTORY REPORT")
    print(40 * "=")
    print("\n \n" )
    print("OVERALL STATS")
    print("_______________")
    print(f"Total trades: {count_trades(trades)}")
    print(f"Total P&L: {total_pnl(trades)}")
    print(f"Win rate: {win_count(trades) / len(trades) * 100:.2f}%")
    print(f"Max Drawdown: {max_drawdown(trades)}")
    print(f"Avg Duration: {average_duration(trades)}")
    print("\n \n")
    print("Per pair breakdown")
    print("_______________")

    for pair in ["EURUSD", "GBPUSD", "USDJPY"]:
        d = stats_for_pair(trades, pair)
        print(f"{pair}:  {d['count']} trades, PnL {d["total_pnl"]}, Win rate {d['win_rate']*100:.2f}%, Avg dur {d['avg_duration']:.2f} min")

    print("")
    print("\n \n")
    print("Top 3 trades")
    print("_______________")
    print("")
    top_3 = top_3_trades(trades)
    i = 1
    for trade in top_3:
        print(f'{i}. {trade['pair']}, {trade["pnl"]} USD, {trade["duration_min"]} min')
        i += 1

print_report(trades)