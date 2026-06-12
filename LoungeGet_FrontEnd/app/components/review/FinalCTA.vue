<template>
 <div class="py-16 md:py-24 bg-linear-to-br from-info/10 via-background to-info/10 mb-24">
		<div class="container mx-auto">
			<div class="text-center">
        <div class="flex items-center flex-col gap-8">
          <div class="flex flex-col gap-4 px-4 sm:px-0">
            <h2
              class="text-2xl md:text-3xl font-bold text-foreground">
             Help Fellow Travelers Choose Better Lounges
            </h2>
            <p
              class="text-muted-foreground mb-8 max-w-xl mx-auto">
              Share your experience — it takes less than 2 minutes.
            </p>
          </div>

          <div class="flex flex-col sm:flex-row gap-3">
            <UButton
              variant="solid"
              color="info"
              icon="lucide:pen-line"
              href="#"
              size="xl"
              class="hover:opacity-90 dark:hover:text-white dark:focus-visible:text-white p-4 text-2xl transition-all duration-200 ease-in-out">
              Write a Review
            </UButton>
            <UButton
              variant="outline"
              color="info"
              href="/lounges#lounges-searchbar-and-results"
              size="xl"
              class="hover:opacity-90 dark:hover:text-white dark:focus-visible:text-white p-4 text-2xl transition-all duration-200 ease-in-out">
              Explore Lounges
            </UButton>

          </div>


        </div>
        
			</div>
		</div>
	</div>
</template>

<script setup lang="ts">

</script>

<style scoped>

</style>