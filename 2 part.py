from collections import deque

social_graph = {
    "Alice": ["Bob", "Charlie", "Diana"],
    "Bob": ["Alice", "Eve"],
    "Charlie": ["Alice", "Diana", "Frank"],
    "Diana": ["Alice", "Charlie", "Grace"],
    "Eve": ["Bob"],
    "Frank": ["Charlie"],
    "Grace": ["Diana", "Hank"],
    "Hank": ["Grace"]
}

def find_possible_friends_bfs(graph, start_user):
    if start_user not in graph:
        return []
    
    visited = {start_user}
    queue = deque([(start_user, 0)])
    second_degree_friends = set()
    
    while queue:
        current, dist = queue.popleft()
        
        if dist == 2:
            second_degree_friends.add(current)
            continue
        
        if dist < 2:
            for friend in graph.get(current, []):
                if friend not in visited:
                    visited.add(friend)
                    queue.append((friend, dist + 1))
                    
    return sorted(list(second_degree_friends))


def get_friend_recommendations_dfs(graph, start_user):
    if start_user not in graph:
        return []
    
    direct_friends = set(graph.get(start_user, []))
    recommendations = {}
    
    def dfs(current, depth):
        if depth == 2:
            if current != start_user and current not in direct_friends:
                recommendations[current] = recommendations.get(current, 0) + 1
            return
        
        for friend in graph.get(current, []):
            dfs(friend, depth + 1)

    dfs(start_user, 0)
    
    sorted_recommendations = sorted(recommendations.items(), key=lambda x: x[1], reverse=True)
    return sorted_recommendations


if __name__ == "__main__":
    target_user = "Alice"
    print(f"\nАнализ для пользователя: {target_user}")
    
    possible_friends = find_possible_friends_bfs(social_graph, target_user)
    print(f"1. Возможные друзья (друзья друзей): {possible_friends}")
    
    recommendations = get_friend_recommendations_dfs(social_graph, target_user)
    print("2. Рекомендации друзей (отсортированы по количеству общих друзей):")
    
    if not recommendations:
        print("Рекомендаций нет.")
    else:
        for friend, mutual_count in recommendations:
            if mutual_count == 1:
                word = "общий друг"
            elif mutual_count in [2, 3, 4]:
                word = "общих друга"
            else:
                word = "общих друзей"
                
            print(f"   - {friend}: {mutual_count} {word}")