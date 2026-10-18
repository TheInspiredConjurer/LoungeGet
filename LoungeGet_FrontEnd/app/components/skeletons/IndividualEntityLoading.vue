<template>
  <section id="airport_add_or_edit_skeleton">
    <!-- Card -->
    <div class="min-h-full overflow-hidden rounded-lg border border-default bg-default shadow-sm">

      <div class="border-b border-default p-4 sm:px-6">
        <div :class="['w-full flex flex-col lg:flex-row gap-5', (useRoute().meta.addMode)? 'justify-center':'justify-between']">

          <USkeleton :class="['w-full lg:w-51 h-14', (useRoute().meta.addMode)? 'lg:h-12':'lg:h-10']" />

          <USkeleton :class="['h-10 w-27 rounded-md', (useRoute().meta.addMode) ? 'hidden' : '']" />
        </div>
      </div>

      <div class="p-4 sm:p-6">
        <div class="my-4 flex flex-col lg:grid lg:grid-cols-2 gap-10 lg:gap-6">

          <div class="col-span-12 lg:col-span-1">
            <div class="flex flex-col">
              <USkeleton class="h-4 w-30" />
              <USkeleton class="mt-1 h-10.5 w-full rounded-md" />
            </div>
          </div>

          <div class="col-span-12 lg:col-span-1">
            <div class="flex flex-col">
              <USkeleton class="h-4 w-30" />
              <USkeleton class="mt-1 h-10.5 w-full rounded-md" />
            </div>
          </div>

          <div class="col-span-12 lg:col-span-1">
            <div class="flex flex-col">
              <USkeleton class="h-4 w-30" />
              <USkeleton class="mt-1 h-10.5 w-full rounded-md" />
            </div>
          </div>

          <div class="col-span-12 lg:col-span-1">
            <div class="flex flex-col">
              <USkeleton class="h-4 w-30" />
              <USkeleton class="mt-1 h-10.5 w-full rounded-md" />
            </div>
          </div>

          <div class="col-span-12 lg:col-span-1">
            <div class="flex flex-col">
              <USkeleton class="h-4 w-30" />
              <USkeleton class="mt-1 h-11 w-full rounded-md" />
            </div>
          </div>

          <div class="col-span-12 lg:col-span-1">
            <div class="flex flex-col">
              <USkeleton class="h-4 w-30" />
              <USkeleton class="mt-1 h-11 w-full rounded-md" />
            </div>
          </div>

          <div class="col-span-12 lg:col-span-1">
            <div class="flex flex-col">
              <USkeleton class="h-4 w-30" />
              <USkeleton class="mt-1 h-11.5 w-full rounded-md" />
            </div>
          </div>

          <div class="col-span-12 lg:col-span-1">
            <div class="flex flex-col">
              <USkeleton class="h-4 w-30" />
              <USkeleton class="mt-1 h-11 w-full rounded-md" />
            </div>
          </div>

          <div class="col-span-12 lg:col-span-1">
            <div class="flex flex-col">
              <USkeleton class="h-4 w-30" />
              <USkeleton class="mt-1 h-11 w-full rounded-md" />
            </div>
          </div>

          <div class="col-span-12 lg:col-span-1">
            <div class="flex flex-col">
              <USkeleton class="h-4 w-30" />
              <USkeleton class="mt-1 h-11 w-full rounded-md" />
            </div>
          </div>

          <div class="col-span-12 lg:col-span-2">
            <div class="flex flex-col">
              <USkeleton class="h-4 w-30" />
              <USkeleton class="mt-1 h-40 w-full rounded-md" />
            </div>
          </div>
        </div>

        <div class="col-span-12 lg:col-span-2">
          <div class="w-full flex flex-col lg:flex-row gap-2 lg:justify-end">

            <USkeleton class="h-10 w-20 rounded-md" />

            <USkeleton class="h-10 w-20 rounded-md" />
          </div>
        </div>

      </div>
    </div>
  </section>
</template>