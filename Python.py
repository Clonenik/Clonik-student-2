import random
import math
import time

class GeneticAlgorithm:
    def __init__(self, population_size, chromosome_length, mutation_rate):
        self.population_size = population_size
        self.chromosome_length = chromosome_length
        self.mutation_rate = mutation_rate
        self.population = self.initialize_population()

    def initialize_population(self):
        return [[random.randint(0, 1) for _ in range(self.chromosome_length)] for _ in range(self.population_size)]

    def fitness(self, chromosome):
        return sum(chromosome)

    def selection(self):
        tournament = random.sample(self.population, 3)
        tournament.sort(key=lambda x: self.fitness(x), reverse=True)
        return tournament[0]

    def crossover(self, parent1, parent2):
        point = random.randint(1, self.chromosome_length - 2)
        return parent1[:point] + parent2[point:], parent2[:point] + parent1[point:]

    def mutate(self, chromosome):
        for i in range(self.chromosome_length):
            if random.random() < self.mutation_rate:
                chromosome[i] = 1 - chromosome[i]
        return chromosome

    def evolve(self, generations):
        for _ in range(generations):
            new_population = []
            for _ in range(self.population_size // 2):
                parent1 = self.selection()
                parent2 = self.selection()
                child1, child2 = self.crossover(parent1, parent2)
                new_population.append(self.mutate(child1))
                new_population.append(self.mutate(child2))
            self.population = new_population
        best = max(self.population, key=lambda x: self.fitness(x))
        return best, self.fitness(best)

def run_genetic():
    ga = GeneticAlgorithm(50, 40, 0.01)
    best, score = ga.evolve(100)
    print("Best:", best)
    print("Score:", score)

if __name__ == "__main__":
    run_genetic()