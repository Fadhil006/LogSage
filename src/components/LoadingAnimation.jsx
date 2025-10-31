import React from 'react'

const LoadingAnimation = ({ message = 'Processing...', subMessage = '' }) => {
    return (
        <div className="mt-12 flex flex-col items-center space-y-6">
            <div className="relative">
                {/* Animated circles */}
                <div className="relative w-32 h-32">
                    {/* Outer ring - solid spinning ring with gradient */}
                    <div className="absolute inset-0 rounded-full border-4 border-olive/30">
                        <div className="absolute inset-0 rounded-full border-4 border-transparent border-t-olive border-r-olive animate-spin"></div>
                    </div>

                    {/* Middle ring - counter-rotating */}
                    <div className="absolute inset-3 rounded-full border-4 border-gold/30">
                        <div className="absolute inset-0 rounded-full border-4 border-transparent border-b-gold border-l-gold animate-spin" style={{ animationDirection: 'reverse', animationDuration: '1.2s' }}></div>
                    </div>

                    {/* Inner ring - faster spin */}
                    <div className="absolute inset-6 rounded-full border-4 border-olive/30">
                        <div className="absolute inset-0 rounded-full border-4 border-transparent border-t-olive animate-spin" style={{ animationDuration: '0.8s' }}></div>
                    </div>

                    {/* Center pulse */}
                    <div className="absolute inset-0 flex items-center justify-center">
                        <div className="w-10 h-10 bg-gradient-to-br from-olive via-gold to-olive rounded-full animate-pulse shadow-lg shadow-gold/50"></div>
                    </div>
                </div>
            </div>

            {/* Text */}
            <div className="text-center">
                <p className="text-deepgreen dark:text-offwhite font-bold text-xl mb-2">{message}</p>
                {subMessage && (
                    <p className="text-deepgreen/70 dark:text-offwhite/70 text-sm">{subMessage}</p>
                )}
            </div>

            {/* Floating particles */}
            <div className="flex space-x-2">
                <div className="w-2 h-2 bg-olive rounded-full animate-bounce" style={{ animationDelay: '0s' }}></div>
                <div className="w-2 h-2 bg-gold rounded-full animate-bounce" style={{ animationDelay: '0.2s' }}></div>
                <div className="w-2 h-2 bg-olive rounded-full animate-bounce" style={{ animationDelay: '0.4s' }}></div>
            </div>
        </div>
    )
}

export default LoadingAnimation
