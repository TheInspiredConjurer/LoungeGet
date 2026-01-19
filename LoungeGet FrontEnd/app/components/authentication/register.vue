<template>
	<div
		class="min-h-screen bg-linear-to-br from-background via-background to-muted/30 flex">
		<!-- {/* Left Side - Branding & Benefits */} -->
		<div
			class="hidden lg:flex lg:w-1/2 bg-linear-to-br from-primary/10 via-primary/5 to-background p-12 flex-col justify-center relative overflow-hidden">
			<!-- {/* Decorative elements */} -->
			<div class="absolute top-0 left-0 w-full h-full">
				<div
					class="absolute top-20 left-10 w-64 h-64 bg-primary/10 rounded-full blur-3xl" />
				<div
					class="absolute bottom-20 right-10 w-80 h-80 bg-accent/10 rounded-full blur-3xl" />
			</div>

			<div class="relative z-10 max-w-md mx-auto">
				<!-- {/* Logo */} -->
				<Link to="/" class="flex items-center gap-2 mb-12">
					<div class="bg-primary rounded-lg p-2">
						<Plane
							class="h-6 w-6 text-primary-foreground" />
					</div>
					<span class="text-2xl font-bold text-foreground"
						>LoungeGet</span
					>
				</Link>

				<!-- {/* Headline */} -->
				<h1 class="text-4xl font-bold text-foreground mb-4">
					Join the Smarter Way to Travel
				</h1>
				<p class="text-lg text-muted-foreground mb-10">
					Unlock access to premium airport lounges and make
					every journey more comfortable.
				</p>

				<!-- {/* Benefits List */} -->
				<div class="space-y-4">
					<!-- {benefits.map((benefit, index) => (
					<div
						key="{index}"
						class="flex items-center gap-3">
						<div
							class="flex-shrink-0 w-6 h-6 rounded-full bg-primary/20 flex items-center justify-center">
							<Check class="h-4 w-4 text-primary" />
						</div>
						<span class="text-foreground">{benefit}</span>
					</div>
					))} -->
				</div>

				<!-- {/* Testimonial */} -->
				<div
					class="mt-12 p-6 bg-card/50 backdrop-blur-sm rounded-2xl border border-border/50">
					<p class="text-muted-foreground italic mb-4">
						"LoungeGet transformed how I travel. Finding the
						perfect lounge is now effortless!"
					</p>
					<div class="flex items-center gap-3">
						<div
							class="w-10 h-10 rounded-full bg-primary/20 flex items-center justify-center">
							<span
								class="text-sm font-semibold text-primary"
								>JD</span
							>
						</div>
						<div>
							<p
								class="text-sm font-medium text-foreground">
								James D.
							</p>
							<p class="text-xs text-muted-foreground">
								Frequent Traveler
							</p>
						</div>
					</div>
				</div>
			</div>
		</div>

		<!-- {/* Right Side - Form */} -->
		<div
			class="w-full lg:w-1/2 flex items-center justify-center p-6 sm:p-12">
			<div class="w-full max-w-md">
				<!-- {/* Mobile Logo */} -->
				<div
					class="lg:hidden flex items-center justify-center gap-2 mb-8">
					<Link to="/" class="flex items-center gap-2">
						<div class="bg-primary rounded-lg p-2">
							<Plane
								class="h-6 w-6 text-primary-foreground" />
						</div>
						<span class="text-2xl font-bold text-foreground"
							>LoungeGet</span
						>
					</Link>
				</div>

				<!-- {/* Form Header */} -->
				<div class="text-center mb-8">
					<h2
						class="text-2xl sm:text-3xl font-bold text-foreground mb-2">
						Create Your LoungeGet Account
					</h2>
					<p class="text-muted-foreground">
						Discover premium airport lounges, amenities, and
						real traveler reviews worldwide.
					</p>
				</div>

				<!-- {/* Registration Form */} -->
				<!-- <form onSubmit={handleSubmit} class="space-y-5">
            {/* Full Name */} 
            <div class="space-y-2">
              <Label htmlFor="fullName">Full Name</Label>
              <Input
                id="fullName"
                type="text"
                placeholder="Enter your full name"
                value={formData.fullName}
                onChange={(e) => setFormData({ ...formData, fullName: e.target.value })}
                class="h-12"
                required
              />
            </div>

            {/* Email */}
            <div class="space-y-2">
              <Label htmlFor="email">Email Address</Label>
              <Input
                id="email"
                type="email"
                placeholder="Enter your email"
                value={formData.email}
                onChange={(e) => setFormData({ ...formData, email: e.target.value })}
                class="h-12"
                required
              />
            </div>

            {/* Password */}
            <div class="space-y-2">
              <Label htmlFor="password">Password</Label>
              <div class="relative">
                <Input
                  id="password"
                  type={showPassword ? "text" : "password"}
                  placeholder="Create a password"
                  value={formData.password}
                  onChange={(e) => setFormData({ ...formData, password: e.target.value })}
                  class="h-12 pr-12"
                  required
                />
                <button
                  type="button"
                  onClick={() => setShowPassword(!showPassword)}
                  class="absolute right-4 top-1/2 -translate-y-1/2 text-muted-foreground hover:text-foreground transition-colors"
                >
                  {showPassword ? <EyeOff class="h-5 w-5" /> : <Eye class="h-5 w-5" />}
                </button>
              </div>
            </div>

            {/* Confirm Password */}
            <div class="space-y-2">
              <Label htmlFor="confirmPassword">Confirm Password</Label>
              <div class="relative">
                <Input
                  id="confirmPassword"
                  type={showConfirmPassword ? "text" : "password"}
                  placeholder="Confirm your password"
                  value={formData.confirmPassword}
                  onChange={(e) => setFormData({ ...formData, confirmPassword: e.target.value })}
                  class="h-12 pr-12"
                  required
                />
                <button
                  type="button"
                  onClick={() => setShowConfirmPassword(!showConfirmPassword)}
                  class="absolute right-4 top-1/2 -translate-y-1/2 text-muted-foreground hover:text-foreground transition-colors"
                >
                  {showConfirmPassword ? <EyeOff class="h-5 w-5" /> : <Eye class="h-5 w-5" />}
                </button>
              </div>
            </div>

            {/* Terms Checkbox */}
            <div class="flex items-start gap-3">
              <Checkbox
                id="terms"
                checked={formData.agreeToTerms}
                onCheckedChange={(checked) => 
                  setFormData({ ...formData, agreeToTerms: checked as boolean })
                }
                class="mt-1"
              />
              <Label htmlFor="terms" class="text-sm text-muted-foreground leading-relaxed cursor-pointer">
                I agree to the{" "}
                <Link to="/terms" class="text-primary hover:underline">
                  Terms of Service
                </Link>{" "}
                &{" "}
                <Link to="/privacy" class="text-primary hover:underline">
                  Privacy Policy
                </Link>
              </Label>
            </div>

            {/* Submit Button */}
            <Button 
              type="submit" 
              class="w-full h-12 text-base font-semibold"
              disabled={!formData.agreeToTerms}
            >
              Create Account
            </Button>
          </form> -->

				<!-- {/* Divider */} -->
				<div class="relative my-8">
					<div class="absolute inset-0 flex items-center">
						<div class="w-full border-t border-border" />
					</div>
					<div class="relative flex justify-center text-sm">
						<span
							class="bg-background px-4 text-muted-foreground"
							>Or sign up with</span
						>
					</div>
				</div>

				<!-- {/* Social Login Buttons */} -->
				<div class="space-y-3">
					<Button
						variant="outline"
						class="w-full h-12 text-base font-medium"
						type="button">
						<svg class="w-5 h-5 mr-3" viewBox="0 0 24 24">
							<path
								fill="currentColor"
								d="M22.56 12.25c0-.78-.07-1.53-.2-2.25H12v4.26h5.92c-.26 1.37-1.04 2.53-2.21 3.31v2.77h3.57c2.08-1.92 3.28-4.74 3.28-8.09z" />
							<path
								fill="currentColor"
								d="M12 23c2.97 0 5.46-.98 7.28-2.66l-3.57-2.77c-.98.66-2.23 1.06-3.71 1.06-2.86 0-5.29-1.93-6.16-4.53H2.18v2.84C3.99 20.53 7.7 23 12 23z" />
							<path
								fill="currentColor"
								d="M5.84 14.09c-.22-.66-.35-1.36-.35-2.09s.13-1.43.35-2.09V7.07H2.18C1.43 8.55 1 10.22 1 12s.43 3.45 1.18 4.93l2.85-2.22.81-.62z" />
							<path
								fill="currentColor"
								d="M12 5.38c1.62 0 3.06.56 4.21 1.64l3.15-3.15C17.45 2.09 14.97 1 12 1 7.7 1 3.99 3.47 2.18 7.07l3.66 2.84c.87-2.6 3.3-4.53 6.16-4.53z" />
						</svg>
						Continue with Google
					</Button>

					<Button
						variant="outline"
						class="w-full h-12 text-base font-medium"
						type="button">
						<svg
							class="w-5 h-5 mr-3"
							fill="currentColor"
							viewBox="0 0 24 24">
							<path
								d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z" />
						</svg>
						Continue with Facebook
					</Button>

					<Button
						variant="outline"
						class="w-full h-12 text-base font-medium"
						type="button">
						<svg
							class="w-5 h-5 mr-3"
							fill="currentColor"
							viewBox="0 0 24 24">
							<path
								d="M12 2.163c3.204 0 3.584.012 4.85.07 3.252.148 4.771 1.691 4.919 4.919.058 1.265.069 1.645.069 4.849 0 3.205-.012 3.584-.069 4.849-.149 3.225-1.664 4.771-4.919 4.919-1.266.058-1.644.07-4.85.07-3.204 0-3.584-.012-4.849-.07-3.26-.149-4.771-1.699-4.919-4.92-.058-1.265-.07-1.644-.07-4.849 0-3.204.013-3.583.07-4.849.149-3.227 1.664-4.771 4.919-4.919 1.266-.057 1.645-.069 4.849-.069zm0-2.163c-3.259 0-3.667.014-4.947.072-4.358.2-6.78 2.618-6.98 6.98-.059 1.281-.073 1.689-.073 4.948 0 3.259.014 3.668.072 4.948.2 4.358 2.618 6.78 6.98 6.98 1.281.058 1.689.072 4.948.072 3.259 0 3.668-.014 4.948-.072 4.354-.2 6.782-2.618 6.979-6.98.059-1.28.073-1.689.073-4.948 0-3.259-.014-3.667-.072-4.947-.196-4.354-2.617-6.78-6.979-6.98-1.281-.059-1.69-.073-4.949-.073zm0 5.838c-3.403 0-6.162 2.759-6.162 6.162s2.759 6.163 6.162 6.163 6.162-2.759 6.162-6.163c0-3.403-2.759-6.162-6.162-6.162zm0 10.162c-2.209 0-4-1.79-4-4 0-2.209 1.791-4 4-4s4 1.791 4 4c0 2.21-1.791 4-4 4zm6.406-11.845c-.796 0-1.441.645-1.441 1.44s.645 1.44 1.441 1.44c.795 0 1.439-.645 1.439-1.44s-.644-1.44-1.439-1.44z" />
						</svg>
						Continue with Instagram
					</Button>
				</div>

				<!-- {/* Login Link */} -->
				<p class="text-center mt-8 text-muted-foreground">
					Already have an account?{" "}
					<Link
						to="/login"
						class="text-primary font-medium hover:underline">
						Log in
					</Link>
				</p>
			</div>
		</div>
	</div>
</template>

<script setup lang="ts">
const showPassword: Ref<boolean> = ref(false);
const showConfirmPassword: Ref<boolean> = ref(false);
const formData: Ref<{
	fullName: string;
	email: string;
	password: string;
	confirmPassword: string;
	agreeToTerms: boolean;
}> = ref({
	fullName: "",
	email: "",
	password: "",
	confirmPassword: "",
	agreeToTerms: false,
});

const benefits: string[] = [
	"Discover lounges across global airports",
	"Compare amenities before you travel",
	"Read and share trusted reviews",
	"Get insider airport tips & updates",
];

const handleSubmit = (e: Event) => {
	e.preventDefault();
	// Handle form submission
	console.log("Form submitted:", formData.value);
};
</script>

<style scoped></style>
